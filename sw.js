/* Offline support. Pages load from the network when there is one; otherwise from the copy saved on the device.
   After each online visit the whole list is re-checked, so updates need no version change here. */
const SITE = 'study-notes';            // both study sites share one origin, so every cache name starts with this
const FILES = [
  'index.html',
  'review.html',
  'bio3/index.html',
  'exam3/index.html',
  'exam3/test.html',
  'data/exam3-g7a.json',
  'assets/phone.css',
  'assets/study.css',
  'assets/study.js',
];
const PAGES = SITE + '-files', FONTS = SITE + '-fonts', WAIT = 4000;

const keyOf = url => { const u = new URL(url); return u.origin + u.pathname.replace(/\/$/, '/index.html'); };  // ignore ?v=

/* Download everything first and save only if all of it arrived, so pages and scripts always match. */
async function refresh() {
  const got = await Promise.all(FILES.map(async f => {
    const url = new URL(f, self.registration.scope).href;
    const res = await fetch(url, { cache: 'no-cache' });
    if (!res.ok) throw new Error(res.status + ' ' + url);
    return [keyOf(url), res];
  }));
  const cache = await caches.open(PAGES);
  await Promise.all(got.map(([k, res]) => cache.put(k, res)));
}

self.addEventListener('install', e => { self.skipWaiting(); e.waitUntil(refresh()); });
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));

async function page(req) {
  const saved = async () => (await caches.open(PAGES)).match(keyOf(req.url));
  const net = fetch(req);
  net.catch(() => {});
  try {
    const res = await Promise.race([net, new Promise((_, no) => setTimeout(no, WAIT, new Error('slow')))]);
    if (res.status < 500) return res;
    return (await saved()) || res;
  } catch (err) {
    return (await saved()) || net;   // slow with nothing saved: keep waiting for the network
  }
}

async function font(req) {
  const cache = await caches.open(FONTS), hit = await cache.match(req.url);
  if (hit) return hit;
  const res = await fetch(req.url, { mode: 'cors', credentials: 'omit' });
  if (res.ok) await cache.put(req.url, res.clone());
  return res;
}

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.hostname === 'fonts.googleapis.com' || url.hostname === 'fonts.gstatic.com') { e.respondWith(font(req).catch(() => Response.error())); return; }
  if (!req.url.startsWith(self.registration.scope)) return;
  e.respondWith(page(req));
  if (req.mode === 'navigate') e.waitUntil(refresh().catch(() => {}));
});
