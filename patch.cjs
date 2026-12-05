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

const file = path.join(appDir, 'main', 'daemon-bootstrap.js');
let source = fs.readFileSync(file, 'utf8');

// function createDesktopImChannelsBackend(...){if(<cond>)return createHeadlessImChannelsBackend();
const anchor =
  /(function createDesktopImChannelsBackend\([^)]*\)\{)if\(([^;]+?isOversea===!0)\)return (create(?:Headless|Unavailable)ImChannelsBackend)\(\);/;

// A previously patched build is recognized by the Linux branch inside the
// backend factory itself. Checking the whole file for the condition string
// would also match unrelated code in a future upstream build.
const patched =
  /function createDesktopImChannelsBackend\([^)]*\)\{if\(process\.platform===`linux`\|\|/;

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
