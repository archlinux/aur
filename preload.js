// Preload injected before the CLI-served UI. contextIsolation is off so the
// bridge can define `window.__GAMBIARRA_RUST__` / `window.electron` exactly like
// the Tauri initialization script does on Windows.
//
// The bridge is inlined instead of eval'd from bridge.js: the UI ships a CSP
// without 'unsafe-eval', and preload eval is evaluated in the page context.
const { ipcRenderer } = require("electron")

window.__GAMBIARRA_APP_VERSION__ = process.env.GAMBIARRA_VERSION || "5.0.0"
window.__gambiarraInvoke = (method, params) =>
  ipcRenderer.invoke("gambiarra:invoke", method, params || {})

;(function () {
  if (window.__GAMBIARRA_RUST_INSTALLED__) return
  window.__GAMBIARRA_RUST_INSTALLED__ = true

  const pending = new Map()
  let seq = 0

  window.__gambiarraIpcResolve = function (payload) {
    const entry = pending.get(payload.id)
    if (!entry) return
    pending.delete(payload.id)
    if (payload.ok) entry.resolve(payload.result)
    else entry.reject(new Error(payload.error || "Native IPC error"))
  }

  function invoke(method, params) {
    if (typeof window.__gambiarraInvoke === "function") {
      return Promise.resolve(window.__gambiarraInvoke(method, params || {}))
    }
    return new Promise((resolve, reject) => {
      const id = "gb_" + ++seq + "_" + Date.now()
      pending.set(id, { resolve, reject })
      try {
        window.ipc.postMessage(JSON.stringify({ id, method, params: params || {} }))
      } catch (err) {
        pending.delete(id)
        reject(err)
      }
    })
  }

  const appVersion = window.__GAMBIARRA_APP_VERSION__ || "5.0.0"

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
    saveFile: (opts, content) => invoke("saveFile", { ...(opts || {}), content }),
    restart: () => invoke("restart", {}),
  }

  window.electron = window.electron || {}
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
  }

  window.addEventListener(
    "keydown",
    function (e) {
      if (e.key === "F11" && !e.ctrlKey && !e.altKey && !e.metaKey && !e.shiftKey) {
        e.preventDefault()
        invoke("toggleFullscreen", {}).catch(function () {})
      }
    },
    true,
  )
})()