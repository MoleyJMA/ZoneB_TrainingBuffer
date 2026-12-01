// Registers the service worker so the app is installable and works offline.
// "sw.js" is relative to the page, so it works at "/" and at "/repo-name/".
if ("serviceWorker" in navigator) {
  window.addEventListener("load", () => {
    navigator.serviceWorker.register("sw.js").catch((err) => {
      console.warn("Service worker registration failed:", err);
    });
  });
}
