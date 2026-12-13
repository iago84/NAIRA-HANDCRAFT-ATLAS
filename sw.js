const CACHE_NAME = "naira-handcraft-atlas-v2";
const BASE = "/NAIRA-HANDCRAFT-ATLAS/";
const SHELL = [
  BASE, BASE + "index.html", BASE + "offline.html", BASE + "manifest.webmanifest",
  BASE + "assets/css/styles.css", BASE + "assets/js/catalog.js", BASE + "assets/js/app.js",
  BASE + "assets/js/pwa.js", BASE + "assets/icons/atlas-icon.svg", BASE + "assets/icons/atlas-maskable.svg",
  BASE + "data/search-index.json", BASE + "data/resources/shared-sources.json",
  BASE + "assets/diagrams/wirework/wire-identification-plate.svg",
  BASE + "assets/diagrams/wirework/wirework-finishing-inspection.svg"
];
self.addEventListener("install", event => {
  event.waitUntil(caches.open(CACHE_NAME).then(cache => cache.addAll(SHELL)).then(() => self.skipWaiting()));
});
self.addEventListener("activate", event => {
  event.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key)))).then(() => self.clients.claim()));
});
self.addEventListener("fetch", event => {
  const request = event.request;
  if (request.method !== "GET") return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (request.mode === "navigate") {
    event.respondWith(fetch(request).then(response => {
      const copy = response.clone();
      caches.open(CACHE_NAME).then(cache => cache.put(request, copy));
      return response;
    }).catch(async () => (await caches.match(request)) || (await caches.match(BASE + "offline.html"))));
    return;
  }
  event.respondWith(caches.match(request).then(cached => cached || fetch(request).then(response => {
    if (response.ok) {
      const copy = response.clone();
      caches.open(CACHE_NAME).then(cache => cache.put(request, copy));
    }
    return response;
  })));
});
