// Daily Dhikr & Amal Dua — keeps the app working offline
const CACHE = 'daily-dhikr-v3';
const CORE = ['./', './index.html', './manifest.webmanifest', './icon-192.png', './icon-512.png', './apple-touch-icon.png'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

const put = (req, res) => { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); return res; };

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET') return;
  const url = new URL(req.url);
  if (url.origin !== location.origin && !/^fonts\.(googleapis|gstatic)\.com$/.test(url.hostname)) return;
  // The APK and the download and privacy pages always come fresh from the internet
  if (/\.(apk|json)$/.test(url.pathname) || /(download|privacy)\.html$/.test(url.pathname)) return;
  // The app page: try the internet first (to get updates), fall back to the saved copy
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(res => put('./index.html', res)).catch(() => caches.match('./index.html')));
    return;
  }
  // Icons, fonts and other files: use the saved copy, fetch and save if missing
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(res => put(req, res))));
});
