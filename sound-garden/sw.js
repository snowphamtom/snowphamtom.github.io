// Sound Garden offline cache: after the first visit the app opens with no internet.
// Bump VERSION whenever index.html changes so phones pick up the new copy.
const VERSION = 'sound-garden-v11';
const FILES = ['./', 'index.html', 'manifest.webmanifest', 'icon-180.png', 'icon-192.png', 'icon-512.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('sound-garden-') && k !== VERSION).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
// only this app's old copies are removed: other apps on sequesteredyeti.art keep their own offline caches
// network first (so updates arrive), falling back to the cached copy when offline
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET' || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); } return r; })   // never keep an error page as the offline copy
    .catch(() => caches.match(e.request).then(r => r || caches.match('index.html'))));
});
