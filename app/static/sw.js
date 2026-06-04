/*
 * happili Service Worker
 * Caches static assets for offline use.
 * Strategy: Cache-First for static, Network-First for API.
 */

const CACHE_NAME = 'happili-v1';
const STATIC_ASSETS = [
  '/',
  '/static/manifest.json',
  '/static/css/app.css',
  '/static/js/app.js',
  '/static/img/icon-192.png',
  '/static/img/icon-512.png',
  'https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&display=swap',
];

// ── Install: Cache static assets ──────────────────────────
self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => {
      console.log('🟢 SW: Caching static assets');
      return cache.addAll(STATIC_ASSETS);
    })
  );
  self.skipWaiting();
});

// ── Activate: Clean old caches ────────────────────────────
self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => {
      return Promise.all(
        keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))
      );
    })
  );
  self.clients.claim();
});

// ── Fetch: Cache-first for static, Network-first for API ──
self.addEventListener('fetch', (event) => {
  const url = new URL(event.request.url);

  // API requests: Network-first
  if (url.pathname.startsWith('/api/')) {
    event.respondWith(
      fetch(event.request)
        .then((response) => response)
        .catch(() => {
          return new Response(
            JSON.stringify({ error: 'offline', message: 'Du bist offline. Daten werden synchronisiert, sobald du wieder online bist.' }),
            { status: 503, headers: { 'Content-Type': 'application/json' } }
          );
        })
    );
    return;
  }

  // Static assets: Cache-first
  event.respondWith(
    caches.match(event.request).then((cached) => {
      return cached || fetch(event.request).then((response) => {
        // Cache new static assets dynamically
        if (response.status === 200) {
          const clone = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, clone));
        }
        return response;
      });
    })
  );
});
