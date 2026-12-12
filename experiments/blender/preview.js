// bun preview.js — keep scripts/start.py on 5173. Opt in per document:
// http://127.0.0.1:5188/meals/19?step=6&blender=mp4&view=high
// Use blender=webm for VP9, omit blender for the unmodified meal page.
import soup from '../../data/meals/280-mushroom-soup-with-buckwheat.json';

export const cases = [...soup.steps.map((_, i) => `280-${i+1}`), '19-4', '19-6', '19-11', '19-13', '377-5', '113-3', '3-14'];
export const views = [...cases, '19-6-high', '113-3-high'];
export const out = `${import.meta.dirname}/out`;
export const origin = 'http://127.0.0.1:5188';

async function media(request, path) {
  const match = /^\/__blender\/([^/]+)\/(clip\.mp4|clip\.webm|0001\.png|0105\.png)$/.exec(path);
  const download = /^\/__blender\/(pilot\.mp4|recipe-280\.(?:mp4|blend|zip))$/.exec(path);
  if (!download && (!match || !views.includes(match[1]))) return new Response(null, { status: 404 });
  const file = Bun.file(download ? `${out}/${download[1]}` : `${out}/${match[1]}/${match[2]}`);
  if (!(await file.exists())) return new Response(null, { status: 404 });
  const headers = { 'Content-Type': file.type, 'Cache-Control': 'no-store', 'Accept-Ranges': 'bytes' };
  const range = /^bytes=(\d+)-(\d*)$/.exec(request.headers.get('Range'));
  if (!range) return new Response(file, { headers });
  const start = Number(range[1]);
  const end = range[2] ? Math.min(Number(range[2]), file.size - 1) : file.size - 1;
  if (start > end) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${file.size}` } });
  headers['Content-Range'] = `bytes ${start}-${end}/${file.size}`;
  return new Response(file.slice(start, end + 1), { status: 206, headers });
}

async function proxy(request) {
  const { pathname, search, searchParams } = new URL(request.url);
  if (!['127.0.0.1:5188', 'localhost:5188'].includes(request.headers.get('host'))) return new Response(null, { status: 403 });
  if (!['GET', 'HEAD'].includes(request.method)) return new Response(null, { status: 405 });
  if (pathname === '/__blender.js') return new Response(Bun.file(`${import.meta.dirname}/preview-client.js`));
  if (pathname.startsWith('/__blender/')) return media(request, pathname);

  const res = await fetch(`http://127.0.0.1:5173${pathname}${search}`, {
    method: request.method, redirect: 'manual', headers: { Accept: request.headers.get('Accept') || '*/*' },
  });
  if (!/^\/meals\/\d+$/.test(pathname) || !res.ok || !(searchParams.has('step') || searchParams.has('blender'))) return res;
  const script = `<script type="module">import { install } from '/__blender.js'; install(${JSON.stringify(views)})</script>`;
  return new Response((await res.text()).replace('</head>', `${script}</head>`), {
    headers: { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' },
  });
}

if (import.meta.main) {
  Bun.serve({ hostname: '127.0.0.1', port: 5188, fetch: proxy });
  console.log(`${origin}/meals/280?step=2&blender=webm`);
}
