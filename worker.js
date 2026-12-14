// Sirve la página y pone título y descripción propios a cada remero, club y regata.
let META=null;
const esc=s=>String(s).replace(/&/g,'&amp;').replace(/"/g,'&quot;').replace(/</g,'&lt;');
export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.hostname === 'www.ampollados.com.ar') { url.hostname = 'ampollados.com.ar'; return Response.redirect(url.toString(), 301); }
    const m = url.pathname.match(/^\/(remeros|clubes|regatas)\/([^/]+)\/?$/);
    const res = await env.ASSETS.fetch(req);
    if (!m || !(res.headers.get('content-type') || '').includes('text/html')) return res;
    if (!META) { try { META = await (await env.ASSETS.fetch(new Request(url.origin + '/meta.json'))).json(); } catch (e) { META = {}; } }
    const info = META[m[1] + '/' + decodeURIComponent(m[2])];
    if (!info) return res;
    const title = info.t + ' · Ampollados', canon = 'https://ampollados.com.ar' + url.pathname.replace(/\/$/, '');
    const set = (attr, val) => ({ element(e) { e.setAttribute(attr, val); } });
    return new HTMLRewriter()
      .on('title', { element(e) { e.setInnerContent(title); } })
      .on('meta[name="description"]', set('content', info.d))
      .on('meta[property="og:title"]', set('content', title))
      .on('meta[property="og:description"]', set('content', info.d))
      .on('meta[property="og:url"]', set('content', canon))
      .on('link[rel="canonical"]', set('href', canon))
      .transform(res);
  }
};
