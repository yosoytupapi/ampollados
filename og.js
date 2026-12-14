// Tarjeta para compartir (og:image) de cada remero, regata y club.
import { ImageResponse } from 'workers-og';
const esc = s => String(s ?? '').replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const MES = ['enero','febrero','marzo','abril','mayo','junio','julio','agosto','septiembre','octubre','noviembre','diciembre'];
const fecha = d => { const [y, m, dd] = (d || '').split('-'); return y ? `${+dd} de ${MES[+m - 1]} de ${y}` : ''; };
let FONTS = null, LOGO = null;
async function assets(env, origin) {
  if (!FONTS) {
    const f = async p => (await env.ASSETS.fetch(new Request(origin + p))).arrayBuffer();
    FONTS = [{ name: 'BC', data: await f('/fonts/bc700.woff'), weight: 700, style: 'normal' },
             { name: 'B', data: await f('/fonts/b600.woff'), weight: 600, style: 'normal' }];
    const svg = await (await env.ASSETS.fetch(new Request(origin + '/logo.svg'))).text();
    LOGO = 'data:image/svg+xml;base64,' + btoa(unescape(encodeURIComponent(svg)));
  }
}
const stat = (n, label, color) => `<div style="display:flex;flex-direction:column;align-items:center;justify-content:center;background:rgba(255,255,255,0.08);border-radius:18px;padding:14px 26px;margin-right:18px;min-width:150px;border-top:6px solid ${color}"><div style="display:flex;font-family:BC;font-size:64px;color:#fff;line-height:1">${n}</div><div style="display:flex;font-family:B;font-size:24px;color:#cfe0f3;margin-top:6px">${label}</div></div>`;
function card(o) {
  let title = '', sub = '', chip = '', stats = '';
  if (o.k === 'r') {
    title = o.n; sub = o.c; chip = o.x ? 'Timonel' : 'Remero';
    const m = o.m || [0, 0, 0];
    stats = (m[0] ? stat(m[0], m[0] == 1 ? 'oro' : 'oros', '#d9a400') : '') + (m[1] ? stat(m[1], m[1] == 1 ? 'plata' : 'platas', '#9aa7b0') : '') + (m[2] ? stat(m[2], m[2] == 1 ? 'bronce' : 'bronces', '#b36b2d') : '') + stat(o.r, o.r == 1 ? 'regata' : 'regatas', '#75aadb') + (m[0] + m[1] + m[2] ? '' : stat(o.p, o.p == 1 ? 'prueba' : 'pruebas', '#75aadb'));
  } else if (o.k === 'g') {
    title = o.n; sub = fecha(o.f) + (o.p ? ' · ' + o.p : ''); chip = o.c === 'Campeonato' ? 'Campeonato Argentino' : (o.c || 'Regata');
    stats = stat(o.e, 'pruebas', '#75aadb') + `<div style="display:flex;font-family:B;font-size:30px;color:#cfe0f3;align-items:center">Resultados, tiempos y tripulaciones</div>`;
  } else {
    title = o.n; sub = 'Club de remo'; chip = 'Club';
    const m = o.m || [0, 0, 0];
    stats = stat(m[0], 'oros', '#d9a400') + stat(m[1], 'platas', '#9aa7b0') + stat(m[2], 'bronces', '#b36b2d') + stat(o.r, 'regatas', '#75aadb');
  }
  const ts = title.length > 34 ? 64 : title.length > 22 ? 78 : 92;
  return `<div style="display:flex;flex-direction:column;width:1200px;height:630px;background:linear-gradient(135deg,#0b2350 0%,#143d80 100%);padding:56px 70px 0 70px;font-family:B">
  <div style="display:flex;align-items:center">
    <img src="${LOGO}" width="78" height="78" />
    <div style="display:flex;flex-direction:column;margin-left:18px"><div style="display:flex;font-family:BC;font-size:46px;color:#fff;letter-spacing:1px">AMPOLLADOS</div><div style="display:flex;font-size:22px;color:#75aadb">Resultados del remo argentino</div></div>
    <div style="display:flex;margin-left:auto;background:#75aadb;color:#0b2350;font-family:BC;font-size:28px;padding:8px 22px;border-radius:40px">${esc(chip)}</div>
  </div>
  <div style="display:flex;flex-direction:column;margin-top:44px;flex-grow:1">
    <div style="display:flex;font-family:BC;font-size:${ts}px;color:#fff;line-height:1.02">${esc(title)}</div>
    <div style="display:flex;font-size:34px;color:#75aadb;margin-top:12px">${esc(sub)}</div>
    <div style="display:flex;margin-top:34px">${stats}</div>
  </div>
  <div style="display:flex;flex-direction:row;align-items:center;height:70px;width:1060px">
    <div style="display:flex;flex-grow:1;justify-content:flex-start;font-family:BC;font-size:30px;color:#fff">ampollados.com.ar</div>
    <div style="display:flex;width:240px;height:14px"><div style="display:flex;flex:1;background:#75aadb"></div><div style="display:flex;flex:1;background:#fff"></div><div style="display:flex;flex:1;background:#75aadb"></div></div>
  </div></div>`;
}
export async function ogImage(env, url, info, ctx) {
  const cache = caches.default, key = new Request(url.toString());
  const hit = await cache.match(key); if (hit) return hit;
  await assets(env, url.origin);
  let buf;
  try { buf = await new ImageResponse(card(info.o), { width: 1200, height: 630, fonts: FONTS }).arrayBuffer(); }
  catch (e) { await new Promise(r => setTimeout(r, 300)); buf = await new ImageResponse(card(info.o), { width: 1200, height: 630, fonts: FONTS }).arrayBuffer(); }
  const res = new Response(buf, { headers: { 'content-type': 'image/png', 'cache-control': 'public, max-age=604800' } });
  ctx.waitUntil(cache.put(key, res.clone()));
  return res;
}
