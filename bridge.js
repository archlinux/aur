// GambiarraInfinite V5 — native bridge for the Linux desktop shell.
//
// Extracted from the Tauri `GambiarraInfinite.exe` (v5.0.0) initialization
// script. The upstream UI (served by `opencode-cli serve`) expects:
//
//   window.__GAMBIARRA_RUST__   native helpers (openExternal, dialogs, restart)
//   window.electron.larpcode    theme, version badge, updater pills, website
//
// In the Windows build `invoke()` posts a JSON message through the Tauri IPC
// (`window.ipc.postMessage`) and resolves through `window.__gambiarraIpcResolve`.
// On Linux the Electron shell exposes `window.__gambiarraInvoke(method, params)`
// (a Promise) from its preload; the same API is kept so the web UI is unchanged.
(function () {
  if (window.__GAMBIARRA_RUST_INSTALLED__) return;
  window.__GAMBIARRA_RUST_INSTALLED__ = true;

  const pending = new Map();
  let seq = 0;

  // Tauri-compatible response hook (kept for parity / other injected scripts).
  window.__gambiarraIpcResolve = function (payload) {
    const entry = pending.get(payload.id);
    if (!entry) return;
    pending.delete(payload.id);
    if (payload.ok) entry.resolve(payload.result);
    else entry.reject(new Error(payload.error || "Native IPC error"));
  };

  function invoke(method, params) {
    if (typeof window.__gambiarraInvoke === "function") {
      return Promise.resolve(window.__gambiarraInvoke(method, params || {}));
    }
    return new Promise((resolve, reject) => {
      const id = "gb_" + (++seq) + "_" + Date.now();
      pending.set(id, { resolve, reject });
      try {
        window.ipc.postMessage(JSON.stringify({ id, method, params: params || {} }));
      } catch (err) {
        pending.delete(id);
        reject(err);
      }
    });
  }

  const appVersion = window.__GAMBIARRA_APP_VERSION__ || "5.0.0";

  window.__GAMBIARRA_RUST__ = {
    version: appVersion,
    shieldActive: true,
    shieldHash: "",
    engine: "linux-shell",
    openExternal: (url) => invoke("openExternal", { url }),
    openPath: (path) => invoke("openPath", { path }),
    revealPath: (path) => invoke("revealPath", { path }),
    pickDirectory: (opts) => invoke("pickDirectory", opts || {}),
    pickFiles: (opts) => invoke("pickFiles", opts || {}),
    readFile: (path) => invoke("readFile", { path }),
    pickAttachment: async (opts, cb) => {
      const paths = await invoke("pickFiles", { ...(opts || {}), multiple: false })
      if (!paths || paths.length === 0) return
      const text = await invoke("readFile", { path: paths[0] })
      cb?.(
        new File([text], String(paths[0]).split("/").pop() || "session.json", {
          type: "application/json",
        }),
      )
    },
    saveFile: (opts, content) => invoke("saveFile", { ...(opts || {}), content }),
    restart: () => invoke("restart", {}),
  };

  // Compatibility shim for LarpCode theme persistence, version badge,
  // website and updater pills.
  window.electron = window.electron || {};
  window.electron.larpcode = {
    themeGet: () => invoke("themeGet", {}),
    themeSet: (id) => invoke("themeSet", { id }),
    backdropLuminance: () => Promise.resolve(0.06),
    updateStatus: () => Promise.resolve({ ready: false }),
    installUpdate: () => Promise.resolve({ ok: false }),
    confirmUpdate: (info) =>
      invoke("confirmDialog", {
        title: "GambiarraInfinite V5",
        message: "Atualizar para v" + (info && info.version ? info.version : "") + "?",
      }),
    onUpdateReady: () => () => {},
    appVersion: () => Promise.resolve(appVersion),
    openWebsite: () =>
      invoke("openExternal", { url: "https://gambiarraapi.cloud" }).then(() => ({ ok: true })),
  };

  // Native F11 fullscreen toggle.
  window.addEventListener(
    "keydown",
    function (e) {
      if (e.key === "F11" && !e.ctrlKey && !e.altKey && !e.metaKey && !e.shiftKey) {
        e.preventDefault();
        invoke("toggleFullscreen", {}).catch(function () {});
      }
    },
    true,
  );
})();