// welink-wine: Electron 主进程桥接与修复脚本
// 1) 将文件对话框与文件管理器调用桥接到 Linux 原生桌面 (xdg-desktop-portal)
// 2) 接管 electron.Notification 并桥接到 Linux 桌面通知 (org.freedesktop.Notifications)，
//    规避 Electron 22 WindowsToastNotification 在 Wine 下因缺少 WinRT XmlDocument 触发的 UAF 崩溃 (0xc0000005)
// 3) 拦截 WeLink 硬编码的 app.disableHardwareAcceleration() 及禁用后台节流参数，启用 GPU 硬件加速
'use strict';

(function () {
  try {
    const Module = require('module');
    const { EventEmitter } = require('events');
    const electron = require('electron');
    const net = require('net');
    const fs = require('fs');
    const os = require('os');
    const path = require('path');
    const { spawn } = require('child_process');

    const START_EXE = 'C:\\windows\\system32\\start.exe';
    const PYTHON_LINUX = '/usr/bin/python3';
    const HELPER_LINUX = '/opt/welink-wine/welink-filedialog.py';
    const PREFIX = (process.env.WINEPREFIX || '').replace(/\/+$/, '');
    const DRIVE_C = PREFIX ? `${PREFIX}/drive_c` : '';

    function winToLinux(p) {
      if (!p || typeof p !== 'string') return '';
      const s = p.trim();
      if (/^[zZ]:[\\/]/.test(s)) {
        return '/' + s.slice(3).replace(/\\/g, '/').replace(/^\/+/, '');
      }
      if (/^[cC]:[\\/]/.test(s) && DRIVE_C) {
        return DRIVE_C + '/' + s.slice(3).replace(/\\/g, '/').replace(/^\/+/, '');
      }
      if (s.startsWith('/')) return s;
      return '';
    }

    function linuxToWin(p) {
      if (!p || typeof p !== 'string') return '';
      if (DRIVE_C && (p === DRIVE_C || p.startsWith(DRIVE_C + '/'))) {
        const rel = p.slice(DRIVE_C.length).replace(/^\/+/, '').replace(/\//g, '\\');
        return 'C:\\' + rel;
      }
      return 'Z:' + p.replace(/\//g, '\\');
    }

    function spawnLinuxPython(args) {
      const child = spawn(START_EXE, ['/b', '/unix', PYTHON_LINUX, '-I', HELPER_LINUX, ...args], {
        detached: true,
        stdio: 'ignore',
        windowsHide: true,
      });
      child.on('error', () => {});
      child.unref();
    }

    function callHelperAsync(req) {
      return new Promise((resolve, reject) => {
        let settled = false;
        const done = (err, val) => {
          if (settled) return;
          settled = true;
          try {
            server.close();
          } catch (_) {}
          if (err) reject(err);
          else resolve(val);
        };

        const server = net.createServer((sock) => {
          clearTimeout(connectTimer);
          let buf = '';
          sock.on('data', (chunk) => {
            buf += chunk.toString('utf8');
          });
          sock.on('end', () => {
            try {
              const res = JSON.parse(buf.trim());
              if (res && res.error) done(new Error(res.error));
              else done(null, res);
            } catch (e) {
              done(e);
            }
          });
          sock.on('error', (e) => done(e));
          try {
            sock.write(JSON.stringify(req) + '\n');
          } catch (e) {
            done(e);
          }
        });

        const connectTimer = setTimeout(() => {
          done(new Error('Helper connection timeout'));
        }, 4000);

        server.on('error', (e) => {
          clearTimeout(connectTimer);
          done(e);
        });

        server.listen(0, '127.0.0.1', () => {
          const port = server.address().port;
          try {
            spawnLinuxPython([String(port)]);
          } catch (e) {
            clearTimeout(connectTimer);
            done(e);
          }
        });
      });
    }

    function callHelperSync(req) {
      const tmpDir = os.tmpdir();
      const id = `${process.pid}_${Date.now()}_${Math.random().toString(36).slice(2)}`;
      const reqWin = path.join(tmpDir, `welink_fd_${id}.req.json`);
      const resWin = path.join(tmpDir, `welink_fd_${id}.res.json`);
      const reqLinux = winToLinux(reqWin);
      const resLinux = winToLinux(resWin);
      if (!reqLinux || !resLinux) throw new Error('Cannot resolve temp path');

      fs.writeFileSync(reqWin, JSON.stringify(req), 'utf8');
      try {
        spawnLinuxPython(['--file', reqLinux, resLinux]);

        const sab = new Int32Array(new SharedArrayBuffer(4));
        const start = Date.now();
        while (!fs.existsSync(resWin)) {
          if (Date.now() - start > 300000) throw new Error('Sync dialog timeout');
          Atomics.wait(sab, 0, 0, 30);
        }
        const raw = fs.readFileSync(resWin, 'utf8');
        const res = JSON.parse(raw);
        if (res && res.error) throw new Error(res.error);
        return res;
      } finally {
        try { fs.unlinkSync(reqWin); } catch (_) {}
        try { fs.unlinkSync(resWin); } catch (_) {}
      }
    }

    // --- 1. 文件对话框与文件管理器桥接 ---
    if (process.env.WELINK_NATIVE_DIALOG !== '0') {
      const parseArgs = (arg1, arg2) => {
        const BrowserWindow = electron.BrowserWindow;
        const isWin = (w) =>
          w &&
          typeof w === 'object' &&
          ((BrowserWindow && w instanceof BrowserWindow) || typeof w.webContents === 'object');
        const win = isWin(arg1) ? arg1 : null;
        const opts =
          (isWin(arg1) || arg1 == null) && arg2 !== undefined
            ? arg2
            : isWin(arg1)
            ? {}
            : arg1 || {};
        return { win, opts: opts && typeof opts === 'object' ? opts : {} };
      };

      const buildOpenRequest = (opts) => {
        const props = Array.isArray(opts.properties) ? opts.properties : ['openFile'];
        return {
          action: 'dialog',
          mode: props.includes('openDirectory') ? 'folder' : 'open',
          title: typeof opts.title === 'string' ? opts.title : '',
          buttonLabel: typeof opts.buttonLabel === 'string' ? opts.buttonLabel : '',
          defaultPath: typeof opts.defaultPath === 'string' ? opts.defaultPath : '',
          filters: Array.isArray(opts.filters) ? opts.filters : [],
          multiple: props.includes('multiSelections'),
          showHidden: props.includes('showHiddenFiles'),
        };
      };

      const buildSaveRequest = (opts) => ({
        action: 'dialog',
        mode: 'save',
        title: typeof opts.title === 'string' ? opts.title : '',
        buttonLabel: typeof opts.buttonLabel === 'string' ? opts.buttonLabel : '',
        defaultPath: typeof opts.defaultPath === 'string' ? opts.defaultPath : '',
        filters: Array.isArray(opts.filters) ? opts.filters : [],
      });

      const dialog = electron.dialog;
      if (dialog) {
        const origShowOpenDialog = dialog.showOpenDialog.bind(dialog);
        const origShowOpenDialogSync = dialog.showOpenDialogSync.bind(dialog);
        const origShowSaveDialog = dialog.showSaveDialog.bind(dialog);
        const origShowSaveDialogSync = dialog.showSaveDialogSync.bind(dialog);

        dialog.showOpenDialog = async function (arg1, arg2) {
          const { opts } = parseArgs(arg1, arg2);
          try {
            const res = await callHelperAsync(buildOpenRequest(opts));
            const filePaths = (res.paths || []).map(linuxToWin).filter(Boolean);
            return {
              canceled: Boolean(res.canceled || filePaths.length === 0),
              filePaths,
            };
          } catch (_) {
            return origShowOpenDialog(arg1, arg2);
          }
        };

        dialog.showOpenDialogSync = function (arg1, arg2) {
          const { opts } = parseArgs(arg1, arg2);
          try {
            const res = callHelperSync(buildOpenRequest(opts));
            if (res.canceled || !res.paths || res.paths.length === 0) return undefined;
            return res.paths.map(linuxToWin).filter(Boolean);
          } catch (_) {
            return origShowOpenDialogSync(arg1, arg2);
          }
        };

        dialog.showSaveDialog = async function (arg1, arg2) {
          const { opts } = parseArgs(arg1, arg2);
          try {
            const res = await callHelperAsync(buildSaveRequest(opts));
            const filePaths = (res.paths || []).map(linuxToWin).filter(Boolean);
            if (res.canceled || filePaths.length === 0) {
              return { canceled: true, filePath: '' };
            }
            return { canceled: false, filePath: filePaths[0] };
          } catch (_) {
            return origShowSaveDialog(arg1, arg2);
          }
        };

        dialog.showSaveDialogSync = function (arg1, arg2) {
          const { opts } = parseArgs(arg1, arg2);
          try {
            const res = callHelperSync(buildSaveRequest(opts));
            if (res.canceled || !res.paths || res.paths.length === 0) return undefined;
            return linuxToWin(res.paths[0]);
          } catch (_) {
            return origShowSaveDialogSync(arg1, arg2);
          }
        };
      }

      const shell = electron.shell;
      if (shell && typeof shell.showItemInFolder === 'function') {
        const origShowItemInFolder = shell.showItemInFolder.bind(shell);
        shell.showItemInFolder = function (fullPath) {
          if (fullPath && typeof fullPath === 'string') {
            callHelperAsync({ action: 'showItemInFolder', path: fullPath }).catch(() => {
              origShowItemInFolder(fullPath);
            });
            return;
          }
          return origShowItemInFolder(fullPath);
        };
      }
    }

    // --- 2. 接管 electron.Notification（彻底避免 WindowsToastNotification UAF 崩溃） ---
    function decodeXmlEntities(s) {
      return String(s || '')
        .replace(/&lt;/g, '<')
        .replace(/&gt;/g, '>')
        .replace(/&quot;/g, '"')
        .replace(/&apos;/g, "'")
        .replace(/&#(\d+);/g, (_, n) => String.fromCharCode(Number(n)))
        .replace(/&#x([0-9a-fA-F]+);/g, (_, h) => String.fromCharCode(parseInt(h, 16)))
        .replace(/&amp;/g, '&');
    }

    function parseToastXml(xml) {
      const out = { title: '', body: '', iconPath: '' };
      if (!xml || typeof xml !== 'string') return out;
      const texts = [];
      const reText = /<text\b[^>]*>([\s\S]*?)<\/text>/gi;
      let m;
      while ((m = reText.exec(xml)) !== null) {
        const t = decodeXmlEntities(m[1]).trim();
        if (t) texts.push(t);
      }
      if (texts.length > 0) out.title = texts[0];
      if (texts.length > 1) out.body = texts.slice(1).join('\n');
      const mImg = /<image\b[^>]*\bsrc=["']([^"']+)["']/i.exec(xml);
      if (mImg) out.iconPath = decodeXmlEntities(mImg[1]).replace(/^file:\/\/\//i, '');
      return out;
    }

    function buildNotifyPayload(inst) {
      let title = typeof inst.title === 'string' ? inst.title : '';
      let body = typeof inst.body === 'string' ? inst.body : '';
      let iconPath = '';
      let iconPngBase64 = '';

      if ((!title && !body) && typeof inst.toastXml === 'string' && inst.toastXml) {
        const parsed = parseToastXml(inst.toastXml);
        title = parsed.title;
        body = parsed.body;
        iconPath = parsed.iconPath;
      }
      if (typeof inst.subtitle === 'string' && inst.subtitle) {
        body = body ? `${inst.subtitle}\n${body}` : inst.subtitle;
      }

      const icon = inst.icon;
      if (typeof icon === 'string' && icon) {
        iconPath = icon;
      } else if (icon && typeof icon === 'object' && typeof icon.toPNG === 'function') {
        try {
          const empty = typeof icon.isEmpty === 'function' ? icon.isEmpty() : false;
          if (!empty) {
            const buf = icon.toPNG();
            if (buf && buf.length > 0 && buf.length <= 512 * 1024) {
              iconPngBase64 = buf.toString('base64');
            }
          }
        } catch (_) {}
      }

      return {
        action: 'notify',
        title: title || 'WeLink',
        body,
        silent: Boolean(inst.silent),
        urgency: typeof inst.urgency === 'string' ? inst.urgency : 'normal',
        iconPath,
        iconPngBase64,
      };
    }

    function dispatchNativeNotification(inst) {
      process.nextTick(() => {
        try { inst.emit('show'); } catch (_) {}
      });
      if (process.env.WELINK_NATIVE_NOTIFY === '0') return;
      const req = buildNotifyPayload(inst);
      callHelperAsync(req)
        .then((res) => {
          if (res && typeof res.id === 'number' && res.id > 0) {
            inst._linuxNotifyId = res.id;
          }
        })
        .catch(() => {});
    }

    function closeNativeNotification(inst) {
      const nid = inst._linuxNotifyId;
      inst._linuxNotifyId = 0;
      if (nid && process.env.WELINK_NATIVE_NOTIFY !== '0') {
        callHelperAsync({ action: 'closeNotification', id: nid }).catch(() => {});
      }
      process.nextTick(() => {
        try { inst.emit('close'); } catch (_) {}
      });
    }

    class LinuxNotification extends EventEmitter {
      static isSupported() {
        return true;
      }

      constructor(options) {
        super();
        const opts = options && typeof options === 'object' ? options : {};
        this.title = typeof opts.title === 'string' ? opts.title : '';
        this.subtitle = typeof opts.subtitle === 'string' ? opts.subtitle : '';
        this.body = typeof opts.body === 'string' ? opts.body : '';
        this.silent = Boolean(opts.silent);
        this.icon = opts.icon;
        this.hasReply = Boolean(opts.hasReply);
        this.timeoutType = typeof opts.timeoutType === 'string' ? opts.timeoutType : 'default';
        this.replyPlaceholder = typeof opts.replyPlaceholder === 'string' ? opts.replyPlaceholder : '';
        this.sound = typeof opts.sound === 'string' ? opts.sound : '';
        this.urgency = typeof opts.urgency === 'string' ? opts.urgency : 'normal';
        this.actions = Array.isArray(opts.actions) ? opts.actions : [];
        this.closeButtonText = typeof opts.closeButtonText === 'string' ? opts.closeButtonText : '';
        this.toastXml = typeof opts.toastXml === 'string' ? opts.toastXml : '';
        this._linuxNotifyId = 0;
      }

      show() {
        dispatchNativeNotification(this);
      }

      close() {
        closeNativeNotification(this);
      }
    }

    // 2a. 兜底修补原生 Notification.prototype，确保任何路径都绝不触碰崩溃的 C++ WindowsToastNotification::Show
    try {
      const RealNotification = electron.Notification;
      if (RealNotification && RealNotification.prototype) {
        RealNotification.prototype.show = function () {
          dispatchNativeNotification(this);
        };
        RealNotification.prototype.close = function () {
          closeNativeNotification(this);
        };
      }
    } catch (_) {}

    // 2b. 通过 Module._load 代理 require('electron')，使 Notification 直接返回纯 JS 的 LinuxNotification
    try {
      const electronProxy = new Proxy(electron, {
        get(target, prop) {
          if (prop === 'Notification') return LinuxNotification;
          return Reflect.get(target, prop, target);
        },
      });
      const origLoad = Module._load;
      Module._load = function (request, parent, isMain) {
        if (request === 'electron') return electronProxy;
        return origLoad.apply(this, arguments);
      };
    } catch (_) {}
  } catch (_) {}
})();

// --- 3. 启用 GPU 硬件加速并恢复后台节流 ---
// WeLink 内部在 main.jsc 中硬编码调用了 app.disableHardwareAcceleration()，
// 并传入了 disable-raf-throttling / disable-background-timer-throttling / disable-renderer-backgrounding，
// 导致即使去掉命令行 --disable-gpu 也会强制退化到 SwiftShader CPU 软件渲染且后台不节流。
// 默认拦截这些调用以启用 GPU 硬件加速（设 WELINK_DISABLE_GPU=1 可回退软件渲染）。
if (process.env.WELINK_DISABLE_GPU !== '1') {
  try {
    const { app } = require('electron');
    if (app) {
      if (typeof app.disableHardwareAcceleration === 'function') {
        app.disableHardwareAcceleration = function () {};
      }
      if (app.commandLine && typeof app.commandLine.appendSwitch === 'function') {
        const origAppendSwitch = app.commandLine.appendSwitch.bind(app.commandLine);
        const blockedSwitches = new Set([
          'disable-gpu',
          'disable-gpu-compositing',
          'disable-raf-throttling',
          'disable-background-timer-throttling',
          'disable-renderer-backgrounding',
        ]);
        app.commandLine.appendSwitch = function (sw, ...rest) {
          if (typeof sw === 'string' && blockedSwitches.has(sw.replace(/^--+/, ''))) {
            return;
          }
          return origAppendSwitch(sw, ...rest);
        };
      }
    }
  } catch (_) {}
}
