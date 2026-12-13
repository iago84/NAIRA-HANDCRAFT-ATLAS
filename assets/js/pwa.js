(() => {
  const base = "/NAIRA-HANDCRAFT-ATLAS/";
  const installButton = document.createElement("button");
  installButton.type = "button";
  installButton.className = "language-toggle pwa-install-button";
  installButton.textContent = "Instalar";
  installButton.setAttribute("aria-label", "Instalar NAIRA Handcraft Atlas");
  installButton.hidden = true;
  const actions = document.querySelector(".header-actions");
  if (actions) actions.prepend(installButton);
  let installPrompt = null;
  window.addEventListener("beforeinstallprompt", event => {
    event.preventDefault();
    installPrompt = event;
    installButton.hidden = false;
  });
  installButton.addEventListener("click", async () => {
    if (!installPrompt) return;
    installPrompt.prompt();
    await installPrompt.userChoice;
    installPrompt = null;
    installButton.hidden = true;
  });
  window.addEventListener("appinstalled", () => {
    installPrompt = null;
    installButton.hidden = true;
  });
  if ("serviceWorker" in navigator && location.protocol === "https:") {
    window.addEventListener("load", () => navigator.serviceWorker.register(base + "sw.js", {scope: base}).catch(error => console.warn("PWA registration failed", error)));
  }
  const isIOS = /iphone|ipad|ipod/i.test(navigator.userAgent) && !window.MSStream;
  if (isIOS && !window.matchMedia("(display-mode: standalone)").matches && actions) {
    const hint = document.createElement("span");
    hint.className = "pwa-ios-hint";
    hint.textContent = "iOS: Compartir → Añadir a pantalla de inicio";
    hint.title = "En Safari, usa Compartir y después Añadir a pantalla de inicio.";
    actions.append(hint);
  }
})();
