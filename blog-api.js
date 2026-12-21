// API del blog: notas y comentarios en D1, login con Google (token de Google Identity Services).
const J = (o, s = 200) => new Response(JSON.stringify(o), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
let KEYS = null, KEYS_AT = 0, READY = false;
const b64u = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/') + '==='.slice((s.length + 3) % 4)), c => c.charCodeAt(0));
async function googleUser(req, env) {
  const a = req.headers.get('authorization') || ''; const t = a.startsWith('Bearer ') ? a.slice(7) : '';
  if (!t || !env.GOOGLE_CLIENT_ID) return null;
  const [h, p, s] = t.split('.'); if (!s) return null;
  try {
    const head = JSON.parse(new TextDecoder().decode(b64u(h))), pay = JSON.parse(new TextDecoder().decode(b64u(p)));
    if (!KEYS || Date.now() - KEYS_AT > 3600e3) { KEYS = (await (await fetch('https://www.googleapis.com/oauth2/v3/certs')).json()).keys; KEYS_AT = Date.now(); }
    const jwk = KEYS.find(k => k.kid === head.kid); if (!jwk) return null;
    const key = await crypto.subtle.importKey('jwk', jwk, { name: 'RSASSA-PKCS1-v1_5', hash: 'SHA-256' }, false, ['verify']);
    const ok = await crypto.subtle.verify('RSASSA-PKCS1-v1_5', key, b64u(s), new TextEncoder().encode(h + '.' + p));
    if (!ok || pay.aud !== env.GOOGLE_CLIENT_ID || !['accounts.google.com', 'https://accounts.google.com'].includes(pay.iss) || pay.exp * 1000 < Date.now() || !pay.email_verified) return null;
    const admins = String(env.ADMIN_EMAILS || '').toLowerCase().split(',').map(x => x.trim()).filter(Boolean);
    return { sub: pay.sub, email: pay.email, name: pay.name || pay.email.split('@')[0], pic: pay.picture || '', admin: admins.includes(String(pay.email).toLowerCase()) };
  } catch (e) { return null; }
}
async function setup(db) {
  if (READY) return;
  await db.batch([
    db.prepare('CREATE TABLE IF NOT EXISTS notas (slug TEXT PRIMARY KEY, titulo TEXT NOT NULL, cat TEXT, bajada TEXT, cuerpo TEXT NOT NULL, autor TEXT, publicada INTEGER DEFAULT 0, creada TEXT, editada TEXT)'),
    db.prepare('CREATE TABLE IF NOT EXISTS comentarios (id INTEGER PRIMARY KEY AUTOINCREMENT, nota TEXT NOT NULL, padre INTEGER, sub TEXT NOT NULL, nombre TEXT, foto TEXT, cuerpo TEXT NOT NULL, creado TEXT, oculto INTEGER DEFAULT 0)'),
    db.prepare('CREATE INDEX IF NOT EXISTS c_nota ON comentarios(nota)')]);
  READY = true;
}
const slugify = s => String(s).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 80);
export async function blogApi(req, env, url) {
  if (!env.DB) return J({ error: 'El blog todavía no está configurado.' }, 503);
  const db = env.DB; await setup(db);
  const path = url.pathname.replace(/^\/api\//, '').replace(/\/$/, '').split('/');
  const m = req.method; const u = await googleUser(req, env);
  if (path[0] === 'yo') return J(u ? { nombre: u.name, foto: u.pic, admin: u.admin } : null);
  if (path[0] === 'notas' && !path[1]) {
    if (m === 'GET') {
      const all = u && u.admin && url.searchParams.get('todas');
      const r = await db.prepare('SELECT n.slug,n.titulo,n.cat,n.bajada,n.autor,n.publicada,n.creada,(SELECT COUNT(*) FROM comentarios c WHERE c.nota=n.slug AND c.oculto=0) AS nc FROM notas n ' + (all ? '' : 'WHERE publicada=1 ') + 'ORDER BY creada DESC LIMIT 100').all();
      return J(r.results);
    }
    if (m === 'POST') {
      if (!u || !u.admin) return J({ error: 'Solo los editores pueden escribir notas.' }, 403);
      const b = await req.json().catch(() => ({}));
      const titulo = String(b.titulo || '').trim().slice(0, 200), cuerpo = String(b.cuerpo || '').slice(0, 60000);
      if (!titulo || !cuerpo.trim()) return J({ error: 'Falta el título o el texto.' }, 400);
      const slug = slugify(b.slug || titulo); const now = new Date().toISOString();
      await db.prepare('INSERT INTO notas (slug,titulo,cat,bajada,cuerpo,autor,publicada,creada,editada) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?8) ON CONFLICT(slug) DO UPDATE SET titulo=?2,cat=?3,bajada=?4,cuerpo=?5,autor=?6,publicada=?7,editada=?8')
        .bind(slug, titulo, String(b.cat || '').slice(0, 80), String(b.bajada || '').slice(0, 400), cuerpo, String(b.autor || u.name).slice(0, 80), b.publicada ? 1 : 0, now).run();
      return J({ slug });
    }
  }
  if (path[0] === 'notas' && path[1]) {
    const slug = path[1];
    if (!path[2]) {
      if (m === 'GET') {
        const n = await db.prepare('SELECT * FROM notas WHERE slug=?1').bind(slug).first();
        if (!n || (!n.publicada && !(u && u.admin))) return J({ error: 'No encontramos esa nota.' }, 404);
        const c = await db.prepare('SELECT id,padre,nombre,foto,cuerpo,creado,oculto,sub FROM comentarios WHERE nota=?1 ' + (u && u.admin ? '' : 'AND oculto=0 ') + 'ORDER BY id').bind(slug).all();
        return J({ nota: n, comentarios: c.results.map(x => ({ ...x, mio: !!(u && u.sub === x.sub), sub: undefined })) });
      }
      if (m === 'DELETE') {
        if (!u || !u.admin) return J({ error: 'Solo los editores pueden borrar notas.' }, 403);
        await db.batch([db.prepare('DELETE FROM notas WHERE slug=?1').bind(slug), db.prepare('DELETE FROM comentarios WHERE nota=?1').bind(slug)]);
        return J({ ok: 1 });
      }
    }
    if (path[2] === 'comentarios' && m === 'POST') {
      if (!u) return J({ error: 'Entrá con tu cuenta de Google para comentar.' }, 401);
      const n = await db.prepare('SELECT publicada FROM notas WHERE slug=?1').bind(slug).first();
      if (!n || !n.publicada) return J({ error: 'No encontramos esa nota.' }, 404);
      const b = await req.json().catch(() => ({})); const cuerpo = String(b.cuerpo || '').trim().slice(0, 3000);
      if (cuerpo.length < 2) return J({ error: 'El comentario está vacío.' }, 400);
      const since = new Date(Date.now() - 864e5).toISOString();
      const k = await db.prepare('SELECT COUNT(*) AS k FROM comentarios WHERE sub=?1 AND creado>?2').bind(u.sub, since).first();
      if (k.k >= 30) return J({ error: 'Llegaste al máximo de comentarios por hoy. Probá mañana.' }, 429);
      const padre = Number.isInteger(b.padre) ? b.padre : null;
      await db.prepare('INSERT INTO comentarios (nota,padre,sub,nombre,foto,cuerpo,creado) VALUES (?1,?2,?3,?4,?5,?6,?7)').bind(slug, padre, u.sub, u.name.slice(0, 80), u.pic, cuerpo, new Date().toISOString()).run();
      return J({ ok: 1 });
    }
  }
  if (path[0] === 'comentarios' && path[1] && m === 'DELETE') {
    if (!u) return J({ error: 'Tenés que entrar con Google.' }, 401);
    const c = await db.prepare('SELECT sub FROM comentarios WHERE id=?1').bind(+path[1]).first();
    if (!c) return J({ error: 'No existe.' }, 404);
    if (!u.admin && c.sub !== u.sub) return J({ error: 'Solo podés borrar tus comentarios.' }, 403);
    await db.prepare('UPDATE comentarios SET oculto=1 WHERE id=?1').bind(+path[1]).run();
    return J({ ok: 1 });
  }
  return J({ error: 'No existe.' }, 404);
}
