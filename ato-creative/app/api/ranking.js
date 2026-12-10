// Ranking geral do ATO Tour de Verão (função da Vercel).
// Banco: Upstash Redis (Vercel → Storage → Upstash for Redis). A Vercel cria sozinha as variáveis
// KV_REST_API_URL / KV_REST_API_TOKEN (ou UPSTASH_REDIS_REST_URL / UPSTASH_REDIS_REST_TOKEN).
// GET  /api/ranking?jogo=surf  → { top: [{ n, p }] }   (10 melhores)
// GET  /api/ranking?todos=1    → { altinha: [...], areia: [...], trilha: [...], surf: [...] }   (telão)
// POST /api/ranking { jogo, nome, pts } → { top, pos }
const MAX = { altinha: 2000, areia: 20000, trilha: 20000, surf: 60000 };
const URL_ = process.env.KV_REST_API_URL || process.env.UPSTASH_REDIS_REST_URL;
const TOKEN = process.env.KV_REST_API_TOKEN || process.env.UPSTASH_REDIS_REST_TOKEN;
async function redis(cmds) {
  const r = await fetch(URL_.replace(/\/$/, '') + '/pipeline', { method: 'POST', headers: { Authorization: 'Bearer ' + TOKEN, 'Content-Type': 'application/json' }, body: JSON.stringify(cmds) });
  if (!r.ok) throw new Error('redis ' + r.status);
  return (await r.json()).map(x => { if (x.error) throw new Error(x.error); return x.result; });
}
const lista = a => { const o = []; for (let i = 0; i + 1 < (a || []).length; i += 2) o.push({ n: String(a[i]).split(':')[0], p: Number(a[i + 1]) }); return o; };
const top10 = id => ['ZREVRANGE', 'ato:rank:' + id, '0', '9', 'WITHSCORES'];
module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  if (!URL_ || !TOKEN) return res.status(503).json({ erro: 'banco não configurado' });
  try {
    if (req.method === 'GET') {
      const q = req.query || {};
      if (q.todos !== undefined) { const ids = Object.keys(MAX), r = await redis(ids.map(top10)), o = {}; ids.forEach((id, i) => { o[id] = lista(r[i]); }); return res.status(200).json(o); }
      const id = String(q.jogo || ''); if (!MAX[id]) return res.status(400).json({ erro: 'jogo inválido' });
      const [r] = await redis([top10(id)]); return res.status(200).json({ top: lista(r) });
    }
    if (req.method === 'POST') {
      let b = req.body; if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = null; } } b = b || {};
      const id = String(b.jogo || ''), nome = String(b.nome || '').toUpperCase(), pts = Number(b.pts);
      if (!MAX[id] || !/^[A-Z]{1,3}$/.test(nome) || !Number.isInteger(pts) || pts < 1 || pts > MAX[id]) return res.status(400).json({ erro: 'dados inválidos' });
      const ip = String(req.headers['x-forwarded-for'] || req.headers['x-real-ip'] || 'x').split(',')[0].trim(), kr = 'ato:rl:' + ip;
      const [, n] = await redis([['SET', kr, '0', 'EX', '60', 'NX'], ['INCR', kr]]); if (n > 12) return res.status(429).json({ erro: 'calma aí' });
      const k = 'ato:rank:' + id, m = nome + ':' + Date.now() + ':' + Math.random().toString(36).slice(2, 6);
      const r = await redis([['ZADD', k, String(pts), m], ['ZREMRANGEBYRANK', k, '0', '-101'], ['ZREVRANK', k, m], top10(id)]);
      return res.status(200).json({ top: lista(r[3]), pos: r[2] === null ? null : r[2] + 1 });
    }
    res.setHeader('Allow', 'GET, POST'); return res.status(405).json({ erro: 'método' });
  } catch (e) { return res.status(502).json({ erro: 'banco fora do ar' }); }
};
