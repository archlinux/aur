#!/usr/bin/env node
// Apply the minimal Linux compatibility patch to the unpacked app tree.
//
// Upstream only treats macOS and Windows as first-class desktop platforms. The
// one place that actually breaks on Linux is the enterprise IM channel
// backend: it is instantiated for every non-overseas build and its native
// binding does not exist for Linux, which makes the daemon fail to boot.
// Upstream already ships a headless fallback (used for the overseas edition);
// on Linux we take that path too.
'use strict';

const fs = require('node:fs');
const path = require('node:path');

const appDir = process.argv[2];
if (!appDir) {
  console.error('usage: patch.cjs <app-dir>');
  process.exit(2);
}

// 5.13.2 把工厂从 daemon-bootstrap.js 移到 daemon-wb-net-routing.js，
// 且后续还可能继续搬文件，这里按「哪个 main/*.js 定义了该工厂」定位。
const mainDir = path.join(appDir, 'main');
const factoryFile = fs
  .readdirSync(mainDir)
  .filter((name) => name.endsWith('.js'))
  .map((name) => path.join(mainDir, name))
  .find((candidate) =>
    fs.readFileSync(candidate, 'utf8').includes('function createDesktopImChannelsBackend('),
  );
if (!factoryFile) {
  console.error('patch: createDesktopImChannelsBackend not found under main/');
  process.exit(1);
}
const file = factoryFile;
let source = fs.readFileSync(file, 'utf8');

// function createDesktopImChannelsBackend(...){if(<cond>)return createHeadlessImChannelsBackend();
const anchor =
  /(function createDesktopImChannelsBackend\([^)]*\)\{)if\(([^;]+?isOversea===!0)\)return (create(?:Headless|Unavailable)ImChannelsBackend)\(\);/;

// A previously patched build is recognized by the Linux branch inside the
// backend factory itself. Checking the whole file for the condition string
// would also match unrelated code in a future upstream build.
const patched = /function createDesktopImChannelsBackend\([^)]*\)\{if\(process\.platform===`linux`\|\|/;

if (patched.test(source)) {
  console.log('patch: already applied');
  process.exit(0);
}
if (!anchor.test(source)) {
  console.error('patch: createDesktopImChannelsBackend anchor not found; upstream layout changed');
  process.exit(1);
}

source = source.replace(
  anchor,
  (match, head, condition, factory) =>
    `${head}if(process.platform===\`linux\`||${condition})return ${factory}();`,
);

// A future upstream build could reshape the anchor so the replacement still
// matches but produces invalid code; refuse to ship that.
try {
  new (require('node:vm').Script)(source);
} catch (error) {
  console.error(`patch: patched bundle does not parse: ${error.message}`);
  process.exit(1);
}

fs.writeFileSync(file, source);
console.log('patch: Linux uses the headless IM channel backend');

// 2) Wayland 下的默认全局快捷键。
//
// 上游在启动时无条件注册 toggle-window 快捷键（默认 Shift+Alt+W），Electron 在
// Wayland 会走 XDG GlobalShortcuts portal，GNOME 因此每次启动都弹
// "Add Keyboard Shortcuts" 授权窗。这里只跳过「仍是上游默认值」的注册（由启动器
// 通过环境变量开启），用户在设置里自定义过的快捷键仍然照常注册。
const mainFile = path.join(appDir, 'main', 'main-bootstrap.js');
let mainSource = fs.readFileSync(mainFile, 'utf8');
const shortcutMarker = 'WORKBUDDY_WAYLAND_NO_DEFAULT_SHORTCUT';
if (mainSource.includes(shortcutMarker)) {
  console.log('patch: toggle shortcut skip already present');
} else {
  const shortcutAnchor = 'register(e){let t=e??loadToggleWindowAccelerator();';
  const hits = mainSource.split(shortcutAnchor).length - 1;
  if (hits !== 1) {
    console.error(
      `patch: toggle-window shortcut anchor matched ${hits} times; upstream layout changed`,
    );
    process.exit(1);
  }
  mainSource = mainSource.replace(
    shortcutAnchor,
    `${shortcutAnchor}if(process.env.${shortcutMarker}===\`1\`&&t===DEFAULT_TOGGLE_WINDOW_ACCELERATOR){this.unregister();return!0}`,
  );
  try {
    new (require('node:vm').Script)(mainSource);
  } catch (error) {
    console.error(`patch: patched main-bootstrap does not parse: ${error.message}`);
    process.exit(1);
  }
  fs.writeFileSync(mainFile, mainSource);
  console.log('patch: skip upstream default toggle shortcut on Wayland');
}

// 3) Wayland 下的默认截图快捷键。
//
// 渲染进程启动时会调用 pushGlobalShortcutsToMainProcess()，把每个 scope 为
// global 的快捷键的「用户值或上游默认值」推给主进程；其中 updateScreenshot()
// 直接走 im-window-host 的 updateAccelerator()，无条件下发
// globalShortcut.register。截图默认值（Linux 取 defaultWin，当前 Alt+Ctrl+A）
// 因此也会在每次启动时触发同一个 portal 授权窗。与 toggle-window 一样，只在
// 「仍是上游默认值」时跳过；用户自定义过的值照常注册。默认值在构建时从渲染
// 进程资产中提取，提取不到就让构建失败，避免上游改默认值后守卫静默失效。
const imFile = path.join(appDir, 'main', 'im-window-host.js');
let imSource = fs.readFileSync(imFile, 'utf8');
if (imSource.includes(shortcutMarker)) {
  console.log('patch: screenshot shortcut skip already present');
} else {
  const rendererDir = path.join(appDir, 'renderer', 'assets');
  let screenshotDefault = null;
  for (const name of fs.readdirSync(rendererDir)) {
    if (!name.endsWith('.js')) continue;
    const chunk = fs.readFileSync(path.join(rendererDir, name), 'utf8');
    const at = chunk.indexOf('id:`screenshot`');
    if (at < 0) continue;
    const found = /defaultWin:`([^`]+)`/.exec(chunk.slice(at, at + 400));
    if (!found) continue;
    if (screenshotDefault && screenshotDefault !== found[1]) {
      console.error('patch: screenshot default differs between renderer chunks');
      process.exit(1);
    }
    screenshotDefault = found[1];
  }
  if (!screenshotDefault) {
    console.error('patch: screenshot default accelerator not found in renderer assets');
    process.exit(1);
  }

  const imAnchor = 'updateAccelerator(e){let t=e.trim();';
  const imHits = imSource.split(imAnchor).length - 1;
  if (imHits !== 1) {
    console.error(
      `patch: screenshot shortcut anchor matched ${imHits} times; upstream layout changed`,
    );
    process.exit(1);
  }
  imSource = imSource.replace(
    imAnchor,
    `${imAnchor}if(process.env.${shortcutMarker}===\`1\`&&t===\`${screenshotDefault}\`){this.unregisterShortcut();return!0}`,
  );
  try {
    new (require('node:vm').Script)(imSource);
  } catch (error) {
    console.error(`patch: patched im-window-host does not parse: ${error.message}`);
    process.exit(1);
  }
  fs.writeFileSync(imFile, imSource);
  console.log(
    `patch: skip upstream default screenshot shortcut on Wayland (${screenshotDefault})`,
  );
}
