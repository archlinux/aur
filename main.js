// GambiarraInfinite V5 — Linux desktop shell.
//
// The v5 Windows build replaced Electron with Tauri: the shell starts the
// bundled `opencode-cli serve`, opens the web UI served by the CLI and injects
// a small native bridge (`window.__GAMBIARRA_RUST__` / `window.electron.larpcode`).
// This is the Linux equivalent: Electron owns the window and the native dialogs,
// the CLI serves the UI and the /_larpcode API.
const {
  app,
  BrowserWindow,
  Menu,
  dialog,
  ipcMain,
  nativeTheme,
  session,
  shell,
} = require("electron")
const { spawn } = require("node:child_process")
const fs = require("node:fs")
const os = require("node:os")
const path = require("node:path")

const VERSION = "5.0.0"
const APP_TITLE = "GambiarraInfinite V5"

const APP_DIR = __dirname
const ENGINE =
  process.env.GAMBIARRA_ENGINE_BIN || path.join(APP_DIR, "opencode-cli")
const WARP_INSTALLER = path.join(APP_DIR, "warp-install.sh")

// Match the v4/v5 Windows layout (`%APPDATA%\ai.larpcode.desktop.dev\xdg`), so
// upgrading keeps sessions, settings and the Marketplace key.
const CONFIG_HOME =
  process.env.XDG_CONFIG_HOME || path.join(os.homedir(), ".config")
const USER_DATA =
  process.env.GAMBIARRA_USER_DATA ||
  path.join(CONFIG_HOME, "ai.larpcode.desktop.dev")
const XDG = path.join(USER_DATA, "xdg")

app.setName("ai.larpcode.desktop.dev")
app.setPath("userData", USER_DATA)
process.env.GAMBIARRA_VERSION = VERSION

let win = null
let engine = null
let engineInfo = null

function ensureDirs() {
  for (const dir of ["data", "config", "cache", "state"]) {
    fs.mkdirSync(path.join(XDG, dir), { recursive: true })
  }
}

function engineEnv() {
  const env = {
    ...process.env,
    XDG_DATA_HOME: path.join(XDG, "data"),
    XDG_CONFIG_HOME: path.join(XDG, "config"),
    XDG_CACHE_HOME: path.join(XDG, "cache"),
    XDG_STATE_HOME: path.join(XDG, "state"),
    OPENCODE_SERVER_USERNAME: "opencode",
    LARPCODE_WARP_INSTALLER: WARP_INSTALLER,
  }
  const beside = (rel) => path.join(APP_DIR, rel)
  if (fs.existsSync(beside("deps/tor/tor"))) env.LARPCODE_TOR_BIN = beside("deps/tor/tor")
  if (fs.existsSync(beside("deps/tor/geoip"))) env.LARPCODE_TOR_GEOIP = beside("deps/tor/geoip")
  if (fs.existsSync(beside("deps/impersonate/curl-impersonate"))) {
    env.LARPCODE_IMPERSONATE_BIN = beside("deps/impersonate/curl-impersonate")
  }
  if (fs.existsSync(beside("deps/whisper"))) env.GAMBIARRA_WHISPER_DIR = beside("deps/whisper")
  return env
}

function startEngine() {
  return new Promise((resolve, reject) => {
    if (!fs.existsSync(ENGINE)) {
      reject(new Error(`CLI não encontrado em ${ENGINE}`))
      return
    }

    const child = spawn(
      ENGINE,
      ["serve", "--hostname", "127.0.0.1", "--port", "0"],
      {
        cwd: os.homedir(),
        env: engineEnv(),
        stdio: ["ignore", "pipe", "pipe"],
        detached: true,
      },
    )

    let stderr = ""
    let settled = false
    let url = null
    let password = null
    const timer = setTimeout(() => {
      if (settled) return
      settled = true
      reject(new Error("O CLI não iniciou em 30 segundos."))
    }, 30000)

    const done = () => {
      if (settled || !url || !password) return
      settled = true
      clearTimeout(timer)
      resolve({ child, url, password })
    }

    child.stdout.on("data", (chunk) => {
      const text = chunk.toString()
      process.stdout.write(text)
      for (const line of text.split(/\r?\n/)) {
        let m = line.match(/server listening on (http:\/\/127\.0\.0\.1:\d+)/)
        if (m) url = m[1]
        m = line.match(/^server password (.+)$/)
        if (m) password = m[1].trim()
      }
      done()
    })
    child.stderr.on("data", (chunk) => {
      stderr += chunk.toString()
      process.stderr.write(chunk)
    })
    child.on("error", (err) => {
      if (settled) return
      settled = true
      clearTimeout(timer)
      reject(err)
    })
    child.on("exit", (code, signal) => {
      if (settled) return
      settled = true
      clearTimeout(timer)
      reject(new Error(`O CLI saiu (${code ?? signal}).\n${stderr.slice(-2000)}`))
    })
  })
}

function stopEngine() {
  const child = engine
  if (!child || child.killed) return
  try {
    process.kill(-child.pid, "SIGTERM")
  } catch {
    try {
      child.kill("SIGTERM")
    } catch {}
  }
  setTimeout(() => {
    try {
      process.kill(-child.pid, "SIGKILL")
    } catch {}
  }, 2000).unref()
}

function openExternal(url) {
  try {
    const parsed = new URL(String(url))
    if (!["http:", "https:", "mailto:"].includes(parsed.protocol)) return { ok: false }
    shell.openExternal(parsed.href)
    return { ok: true }
  } catch {
    return { ok: false }
  }
}

async function pickFiles(params = {}) {
  const properties = ["openFile"]
  if (params.multiple === true) properties.push("multiSelections")
  const filters = []
  if (Array.isArray(params.extensions) && params.extensions.length > 0) {
    filters.push({
      name: params.title || "Arquivos",
      extensions: params.extensions.map((ext) => String(ext).replace(/^\./, "")),
    })
  }
  const result = await dialog.showOpenDialog(win, {
    title: params.title || "Selecionar arquivos",
    properties,
    filters,
  })
  return result.canceled ? null : result.filePaths
}

async function pickDirectory(params = {}) {
  const result = await dialog.showOpenDialog(win, {
    title: params.title || "Selecionar pasta",
    properties: ["openDirectory", "createDirectory"],
  })
  return result.canceled || result.filePaths.length === 0 ? null : result.filePaths[0]
}

async function saveFile(params = {}) {
  const result = await dialog.showSaveDialog(win, {
    title: params.title || "Salvar arquivo",
    defaultPath: params.defaultPath || path.join(os.homedir(), "gambiarra.txt"),
  })
  if (result.canceled || !result.filePath) return false
  const content = params.content ?? ""
  await fs.promises.writeFile(
    result.filePath,
    typeof content === "string" ? content : Buffer.from(content),
  )
  return true
}

function registerIpc() {
  ipcMain.handle("gambiarra:invoke", async (_event, method, params = {}) => {
    switch (method) {
      case "appVersion":
        return VERSION
      case "themeGet":
        return { theme: nativeTheme.shouldUseDarkColors ? "dark" : "light" }
      case "themeSet": {
        const id = String(params.id || "")
        nativeTheme.themeSource = id === "light" ? "light" : id === "dark" ? "dark" : "system"
        return { ok: true }
      }
      case "confirmDialog": {
        const result = await dialog.showMessageBox(win, {
          type: "question",
          buttons: ["Cancelar", "OK"],
          defaultId: 1,
          cancelId: 0,
          title: params.title || APP_TITLE,
          message: params.message || "",
        })
        return { ok: result.response === 1 }
      }
      case "saveFile":
        return saveFile(params)
      case "pickFiles":
      case "selectFiles":
        return pickFiles(params)
      case "pickDirectory":
      case "selectFolder":
        return pickDirectory(params)
      case "openExternal":
        return openExternal(params.url)
      case "openPath": {
        if (!params.path) return false
        const error = await shell.openPath(String(params.path))
        return !error
      }
      case "revealPath": {
        if (!params.path) return false
        const target = String(params.path)
        try {
          const stat = fs.statSync(target)
          if (stat.isDirectory()) {
            const error = await shell.openPath(target)
            return !error
          }
        } catch {}
        shell.showItemInFolder(target)
        return true
      }
      case "toggleFullscreen":
        if (!win) return false
        win.setFullScreen(!win.isFullScreen())
        return true
      case "restart":
        app.relaunch()
        app.exit(0)
        return true
      default:
        throw new Error(`Unsupported IPC method: ${method}`)
    }
  })
}

function buildMenu() {
  const template = [
    {
      label: "Arquivo",
      submenu: [{ role: "quit", label: "Sair" }],
    },
    {
      label: "Editar",
      submenu: [
        { role: "undo", label: "Desfazer" },
        { role: "redo", label: "Refazer" },
        { type: "separator" },
        { role: "cut", label: "Recortar" },
        { role: "copy", label: "Copiar" },
        { role: "paste", label: "Colar" },
        { role: "selectAll", label: "Selecionar tudo" },
      ],
    },
    {
      label: "Ver",
      submenu: [
        { role: "reload", label: "Recarregar" },
        { role: "toggleDevTools", label: "Ferramentas do desenvolvedor" },
        { type: "separator" },
        { role: "resetZoom", label: "Tamanho real" },
        { role: "zoomIn", label: "Ampliar" },
        { role: "zoomOut", label: "Reduzir" },
        { type: "separator" },
        { role: "togglefullscreen", label: "Tela cheia" },
      ],
    },
    {
      label: "Ajuda",
      submenu: [
        {
          label: "GambiarraAPI",
          click: () => openExternal("https://gambiarraapi.cloud"),
        },
      ],
    },
  ]
  Menu.setApplicationMenu(Menu.buildFromTemplate(template))
}

function createWindow(info) {
  const auth =
    "Basic " + Buffer.from(`opencode:${info.password}`).toString("base64")
  const origin = new URL(info.url).origin

  session.defaultSession.webRequest.onBeforeSendHeaders(
    { urls: [`${origin}/*`] },
    (details, callback) => {
      details.requestHeaders.Authorization = auth
      callback({ requestHeaders: details.requestHeaders })
    },
  )

  win = new BrowserWindow({
    width: 1440,
    height: 900,
    minWidth: 900,
    minHeight: 600,
    show: false,
    backgroundColor: "#080808",
    title: APP_TITLE,
    icon: path.join(APP_DIR, "icon.png"),
    webPreferences: {
      preload: path.join(APP_DIR, "preload.js"),
      contextIsolation: false,
      nodeIntegration: false,
      sandbox: false,
      spellcheck: true,
    },
  })

  win.once("ready-to-show", () => win.show())
  win.on("closed", () => {
    win = null
  })

  win.webContents.setWindowOpenHandler(({ url }) => {
    openExternal(url)
    return { action: "deny" }
  })
  win.webContents.on("will-navigate", (event, url) => {
    if (!url.startsWith(origin)) {
      event.preventDefault()
      openExternal(url)
    }
  })

  win.loadURL(info.url)
}

ensureDirs()
registerIpc()
buildMenu()

if (!app.requestSingleInstanceLock()) {
  app.quit()
} else {
  app.on("second-instance", () => {
    if (!win) return
    if (win.isMinimized()) win.restore()
    win.show()
    win.focus()
  })

  app.whenReady().then(async () => {
    try {
      engineInfo = await startEngine()
      engine = engineInfo.child
      createWindow(engineInfo)
    } catch (err) {
      dialog.showErrorBox(APP_TITLE, String(err.message || err))
      app.quit()
    }
  })

  app.on("window-all-closed", () => app.quit())
  app.on("before-quit", stopEngine)
}