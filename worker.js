// Sirve la página y le pone a cada URL su título, descripción, datos estructurados
// y un resumen en HTML (para buscadores y vistas previas). Después la app lo reemplaza.
import { ogImage } from './og.js';
import { blogApi } from './blog-api.js';
let META = null;
let MV = null;
const loadMeta = async (env, url) => { if (!META) { try { META = await (await env.ASSETS.fetch(new Request(url.origin + '/meta.json'))).json(); } catch (e) { META = {}; } } };
const PAGES = new Set(['', 'resultados', 'campeones', 'rankings', 'clubes', 'seleccion', 'colabora', 'faltan', 'calendario', 'previa']);
// Remeros unificados por correcciones: URL vieja -> nueva
const MOVED={'/remeros/pedro-dickson-barc':'/remeros/peter-dickson-barc'};
export default {
  async fetch(req, env, ctx) {
    { const ua=new URL(req.url); if (ua.pathname.startsWith('/api/')) { try { return await blogApi(req, env, ua); } catch (e) { return new Response(JSON.stringify({error:'Error del servidor'}),{status:500,headers:{'content-type':'application/json'}}); } } }
    { const u0=new URL(req.url); const to=MOVED[u0.pathname]; if(to) return Response.redirect(u0.origin+to,301);
      const mr=u0.pathname.match(/^\/remeros\/([^/]+)\/?$/);
      if(mr){ if(!MV){ try{ MV=await (await env.ASSETS.fetch(new Request(u0.origin+'/moved.json'))).json(); }catch(e){ MV={}; } }
        const nw=MV[decodeURIComponent(mr[1])]; if(nw) return Response.redirect(u0.origin+'/remeros/'+nw,301); } }
    const url = new URL(req.url);
    if (url.hostname === 'www.ampollados.com.ar') { url.hostname = 'ampollados.com.ar'; return Response.redirect(url.toString(), 301); }
    const og = url.pathname.match(/^\/og\/(remeros|clubes|regatas)\/([^/]+)\.png$/);
    if (og) {
      await loadMeta(env, url);
      const info = META[og[1] + '/' + decodeURIComponent(og[2])];
      if (info && info.o) { try { return await ogImage(env, url, info, ctx); } catch (e) { return env.ASSETS.fetch(new Request(url.origin + '/og.png')); } }
      return env.ASSETS.fetch(new Request(url.origin + '/og.png'));
    }
    const res = await env.ASSETS.fetch(req);
    if (!(res.headers.get('content-type') || '').includes('text/html')) return res;
    const path = url.pathname.replace(/\/$/, '');
    const m = path.match(/^\/(remeros|clubes|regatas)\/([^/]+)$/);
    let key = null, ssrKey = null;
    if (m) { key = m[1] + '/' + decodeURIComponent(m[2]); ssrKey = key; }
    else { const p = path.replace(/^\//, ''); if (PAGES.has(p)) { key = 'page/' + p; ssrKey = p || 'home'; } }
    if (!key) return res;
    await loadMeta(env, url);
    const info = META[key];
    let head = '', body = '';
    try {
      const r = await env.ASSETS.fetch(new Request(url.origin + '/ssr/' + encodeURI(ssrKey) + '.html'));
      if (r.ok) {
        const t = await r.text();
        if (t.includes('<!--BODY-->')) [head, body] = t.split('<!--BODY-->');
      }
    } catch (e) {}
    const canon = 'https://ampollados.com.ar' + (path || '/');
    const set = (attr, val) => ({ element(e) { e.setAttribute(attr, val); } });
    let rw = new HTMLRewriter();
    if (info) {
      const title = key === 'page/' ? info.t : (key.startsWith('page/') && info.t.startsWith('Ampollados') ? info.t : info.t + ' · Ampollados');
      rw = rw.on('title', { element(e) { e.setInnerContent(title); } })
        .on('meta[name="description"]', set('content', info.d))
        .on('meta[property="og:title"]', set('content', title))
        .on('meta[property="og:description"]', set('content', info.d));
    }
    if (m && info && info.o) {
      const img = 'https://ampollados.com.ar/og/' + m[1] + '/' + encodeURIComponent(decodeURIComponent(m[2])) + '.png?v=2';
      rw = rw.on('meta[property="og:image"]', set('content', img)).on('meta[property="og:image:secure_url"]', set('content', img)).on('meta[name="twitter:image"]', set('content', img));
    }
    rw = rw.on('meta[property="og:url"]', set('content', canon)).on('link[rel="canonical"]', set('href', canon));
    if (head) rw = rw.on('head', { element(e) { e.append(head, { html: true }); } });
    if (body) rw = rw.on('main#main', { element(e) { e.setInnerContent(body, { html: true }); } });
    return rw.transform(res);
  }
};
