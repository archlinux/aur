// Preload injected before the CLI-served UI. contextIsolation is off so the
// bridge can define `window.__GAMBIARRA_RUST__` / `window.electron` exactly like
// the Tauri initialization script does on Windows.
//
// The bridge is inlined instead of eval'd from bridge.js: the UI ships a CSP
// without 'unsafe-eval', and preload eval is evaluated in the page context.
const { ipcRenderer } = require("electron")
const { randomUUID } = require("node:crypto")

window.__GAMBIARRA_APP_VERSION__ = process.env.GAMBIARRA_VERSION || "5.0.0"
window.__gambiarraInvoke = (method, params) =>
  ipcRenderer.invoke("gambiarra:invoke", method, params || {})

// Imported sessions must become copies: the export carries the original
// ses_/msg_ IDs, and re-importing on the same machine returns 409/500. Rewrite
// those IDs (consistently, including references) before the request leaves.
const nativeFetch = window.fetch.bind(window)
window.fetch = async (input, init = {}) => {
  try {
    const url = typeof input === "string" ? input : input?.url || ""
    const method = String(
      init.method || (typeof input !== "string" && input?.method) || "GET",
    ).toUpperCase()
    if (
      method === "POST" &&
      /\/api\/experimental\/session\/import(?:\?|$)/.test(url) &&
      typeof init.body === "string"
    ) {
      const seen = new Map()
      const body = JSON.stringify(JSON.parse(init.body)).replace(
        /"(ses|msg)_[A-Za-z0-9]+"/g,
        (token, prefix) => {
          if (!seen.has(token)) {
            seen.set(
              token,
              `"${prefix}_${randomUUID().replace(/-/g, "").slice(0, 24)}"`,
            )
          }
          return seen.get(token)
        },
      )
      init = { ...init, body }
    }
  } catch {}
  return nativeFetch(input, init)
}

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
  }

  window.electron = window.electron || {}
  window.electron.larpcode = {
    themeGet: () => invoke("themeGet", {}),
    themeSet: (id) => invoke("themeSet", { id }),
    backdropLuminance: () => Promise.resolve(0.06),
    updateStatus: () => invoke("updateStatus", {}),
    installUpdate: () => invoke("installUpdate", {}),
    confirmUpdate: (info) => invoke("confirmUpdate", info || {}),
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