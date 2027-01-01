// Sirve la página y le pone a cada URL su título, descripción, datos estructurados
// y un resumen en HTML (para buscadores y vistas previas). Después la app lo reemplaza.
import { ogImage } from './og.js';
import { blogApi } from './blog-api.js';
let META = null;
let MV = null;
const loadMeta = async (env, url) => { if (!META) { try { META = await (await env.ASSETS.fetch(new Request(url.origin + '/meta.json'))).json(); } catch (e) { META = {}; } } };
const PAGES = new Set(['', 'resultados', 'campeones', 'rankings', 'clubes', 'seleccion', 'colabora', 'faltan', 'calendario', 'previa', 'master', 'privacidad', 'blog', 'buscar', 'aara', 'cara-a-cara', 'cara-a-cara-clubes',
  'resultados/oficial', 'resultados/promocional', 'resultados/travesia', 'resultados/coastal', 'resultados/internacional', 'rankings/records', 'rankings/campeones', 'rankings/clubes', 'rankings/curiosidades']);
// Direcciones viejas o alternativas de la app -> la dirección principal
const ALT = { oficial: '/resultados/oficial', promocional: '/resultados/promocional', travesia: '/resultados/travesia', coastal: '/resultados/coastal', internacional: '/resultados/internacional', regatas: '/resultados', ranking: '/rankings', records: '/rankings/records', historial: '/rankings/campeones', curiosidades: '/rankings/curiosidades', remeros: '/buscar' };
// Páginas de la app que existen pero no conviene que Google indexe
const NOINDEX = /^\/(buscar|cargar|comentarios|escribir(\/.*)?|cara-a-cara(-clubes)?\/.+)$/;
const OTHER = /^\/(cargar|comentarios|escribir(\/.*)?|cara-a-cara(-clubes)?\/.+|blog\/[^/]+)$/;
const ssrGet = async (env, url, k) => { try { const r = await env.ASSETS.fetch(new Request(url.origin + '/ssr/' + encodeURI(k) + '.html')); if (!r.ok) return null; let t = await r.text(); let mm = null; const x = t.match(/^<!--M:([\s\S]*?)-->/); if (x) { try { mm = JSON.parse(x[1]); } catch (e) {} t = t.slice(x[0].length); } return { t, mm }; } catch (e) { return null; } };
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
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
      const sg = await ssrGet(env, url, og[1] + '/' + decodeURIComponent(og[2]));
      let info = sg && sg.mm;
      if (!info) { await loadMeta(env, url); info = META[og[1] + '/' + decodeURIComponent(og[2])]; }
      if (info && info.o) { try { return await ogImage(env, url, info, ctx); } catch (e) { return env.ASSETS.fetch(new Request(url.origin + '/og.png')); } }
      return env.ASSETS.fetch(new Request(url.origin + '/og.png'));
    }
    if (url.pathname === '/sitemap-blog.xml') {
      let rows = [];
      try { if (env.DB) rows = (await env.DB.prepare('SELECT slug, COALESCE(editada, creada) AS f FROM notas WHERE publicada=1 ORDER BY creada DESC').all()).results; } catch (e) {}
      const xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + rows.map(n => '  <url><loc>https://ampollados.com.ar/blog/' + esc(encodeURIComponent(n.slug)) + '</loc>' + (n.f ? '<lastmod>' + esc(String(n.f).slice(0, 10)) + '</lastmod>' : '') + '</url>\n').join('') + '</urlset>\n';
      return new Response(xml, { headers: { 'content-type': 'application/xml; charset=utf-8', 'cache-control': 'public, max-age=3600' } });
    }
    const res0 = await env.ASSETS.fetch(req);
    if (!(res0.headers.get('content-type') || '').includes('text/html')) return res0;
    const path = url.pathname.replace(/\/$/, '');
    { const alt = ALT[path.slice(1)]; if (alt) return Response.redirect(url.origin + alt, 301); }
    const m = path.match(/^\/(remeros|clubes|regatas)\/([^/]+)$/);
    const hm = path.match(/^\/clubes\/([^/]+)\/historia$/);
    const bm = path.match(/^\/blog\/([^/]+)$/);
    let key = null, ssrKey = null;
    if (hm) { key = 'historia/' + decodeURIComponent(hm[1]); ssrKey = key; }
    else if (m) { key = m[1] + '/' + decodeURIComponent(m[2]); ssrKey = key; }
    else { const p = path.replace(/^\//, ''); if (PAGES.has(p)) { key = 'page/' + p; ssrKey = p || 'home'; } }
    let head = '', body = '', status = 200, noindex = NOINDEX.test(path);
    const sg = ssrKey ? await ssrGet(env, url, ssrKey) : null;
    if (sg && sg.t.includes('<!--BODY-->')) [head, body] = sg.t.split('<!--BODY-->');
    let info = sg && sg.mm;
    if (!info && key && !(m && !sg)) { await loadMeta(env, url); info = META[key]; }
    // Nota del blog: título, descripción y texto desde la base del blog
    if (bm) {
      let n = null;
      try { if (env.DB) n = await env.DB.prepare('SELECT slug,titulo,bajada,cuerpo,creada,editada FROM notas WHERE slug=?1 AND publicada=1').bind(decodeURIComponent(bm[1])).first(); } catch (e) {}
      if (n) {
        const txt = String(n.cuerpo || '').replace(/[#*_>`\[\]]/g, '');
        info = { t: n.titulo, d: (n.bajada || txt).replace(/\s+/g, ' ').slice(0, 160) };
        head = '<script type="application/ld+json">' + JSON.stringify({ '@context': 'https://schema.org', '@type': 'Article', headline: n.titulo, description: info.d, datePublished: n.creada, dateModified: n.editada || n.creada, author: { '@type': 'Organization', name: 'Ampollados' }, publisher: { '@type': 'Organization', name: 'Ampollados', logo: { '@type': 'ImageObject', url: 'https://ampollados.com.ar/icon-512.png' } }, mainEntityOfPage: 'https://ampollados.com.ar' + path }).replace(/</g, '\\u003c') + '</script>';
        body = '<div class="wrap ssr"><h1>' + esc(n.titulo) + '</h1>' + (n.bajada ? '<p><b>' + esc(n.bajada) + '</b></p>' : '') + txt.split(/\n{2,}/).map(x => '<p>' + esc(x.trim()) + '</p>').join('') + '</div>';
        key = 'blog';
      } else { status = 404; noindex = true; }
    } else if (m && !info) { status = 404; noindex = true; }
    else if (hm && !info) { noindex = true; }
    else if (!key && !OTHER.test(path)) { status = 404; noindex = true; }
    const res = status === 200 ? res0 : new Response(res0.body, { status, headers: res0.headers });

    const canon = 'https://ampollados.com.ar' + (path || '/');
    const set = (attr, val) => ({ element(e) { e.setAttribute(attr, val); } });
    let rw = new HTMLRewriter();
    if (status === 404) { info = { t: 'Página no encontrada', d: 'Esta página no existe en Ampollados. Buscá a cualquier remero o club del remo argentino.' }; key = 'page/404'; }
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
    if (noindex) rw = rw.on('head', { element(e) { e.append('<meta name="robots" content="noindex,follow">', { html: true }); } });
    // La frase de la portada es el título principal solo en la portada
    if (path !== '') rw = rw.on('section#hero h1', { element(e) { e.tagName = 'p'; e.setAttribute('class', 'h1'); } });
    if (status === 404 && !body) body = '<div class="wrap"><h1>Página no encontrada</h1><p>Esta dirección no existe. Probá buscar al remero o al club desde el buscador.</p></div>';
    if (head) rw = rw.on('head', { element(e) { e.append(head, { html: true }); } });
    if (body) rw = rw.on('#note', { element(e) { e.setInnerContent(''); } });
    if (body) rw = rw.on('main#main', { element(e) { e.setInnerContent(body, { html: true }); } });
    return rw.transform(res);
  }
};
