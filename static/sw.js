/*
 * Service worker for the Zone B Simulation PWA.
 *
 * All paths are RELATIVE to the service worker's scope, so this works both
 * locally (served from "/") and on GitHub Pages (served from "/repo-name/").
 *
 * Strategy: NETWORK FIRST, falling back to cache.
 *   - Online: you always get the latest files after you redeploy.
 *   - Offline: the last cached copy is served, so the sim still runs.
 *
 * Bump CACHE_VERSION to force-clear old caches.
 */
const CACHE_VERSION = "zoneb-v2";
const SCOPE = self.registration.scope;
const PRECACHE = [
  "./",
  "static/style_instructor_page_bffr.css",
  "static/sim_instructor_page_bffr.js",
  "static/pwa_register.js",
  "static/manifest.webmanifest",
  "static/icons/icon-192.png",
  "static/icons/icon-512.png",
  "static/icons/icon-maskable-192.png",
  "static/icons/icon-maskable-512.png",
  "static/icons/apple-touch-icon.png"
].map((p) => new URL(p, SCOPE).href);

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(CACHE_VERSION).then((c) => c.addAll(PRECACHE)).then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((k) => k !== CACHE_VERSION).map((k) => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET" || new URL(req.url).origin !== self.location.origin) return;

  event.respondWith(
    fetch(req)
      .then((res) => {
        if (res && res.ok) {
          const copy = res.clone();
          caches.open(CACHE_VERSION).then((c) => c.put(req, copy));
        }
        return res;
      })
      .catch(() =>
        caches.match(req, { ignoreSearch: true }).then(
          (hit) => hit || (req.mode === "navigate" ? caches.match(new URL("./", SCOPE).href) : undefined)
        )
      )
  );
});
