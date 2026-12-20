#!/usr/bin/env node
// Pin the MiniMax Code desktop bundle to one region and isolate its profile.
//
// The two download channels carry region-specific installers that inline every
// NEXT_PUBLIC_* URL. Through 3.1.11 the channel used here shipped the
// mainland-China build (REGION:"cn", agent.minimax.cn) plus a duplicated region
// module (webpack module 58291) exporting `a1` (isOverseas, false); the intl
// build flipped that flag and rewrote the inlined endpoints. 3.1.12 already
// ships the overseas build and dropped that module, so the flip is optional and
// the region is asserted on .env.local. Both builds rewrite package.json's name
// so Electron derives a distinct userData dir.
//
// The archive is rewritten in place (packed entries only, offsets recomputed)
// because `asar extract` fails on this payload: its header marks Windows/macOS
// prebuilds as unpacked, but the installer ships only the win32-x64 subset.
//
// usage: patch-region.js <app.asar> <intl|cn>
'use strict';

const fs = require('fs');
const path = require('path');

const [, , asarPath, mode] = process.argv;
if (!asarPath || !mode) {
  console.error('usage: patch-region.js <app.asar> <intl|cn>');
  process.exit(2);
}
if (mode !== 'intl' && mode !== 'cn') {
  console.error(`unknown mode: ${mode}`);
  process.exit(2);
}

const INTL_REPLACEMENTS = [
  ['https://agent.minimax.cn', 'https://agent.minimax.io'],
  ['wss://agent.minimax.cn', 'wss://agent.minimax.io'],
  ['https://chat.minimaxi.com', 'https://chat.minimax.io'],
  ['https://account.minimax.cn', 'https://account.minimax.io'],
  ['https://platform.minimaxi.com', 'https://platform.minimax.io'],
  ['https://www.minimaxi.com', 'https://www.minimax.io'],
  ['https://code.minimax.cn', 'https://code.minimax.io'],
  ['wss://code.minimax.cn', 'wss://code.minimax.io'],
  ['https://share.mcode.cn', 'https://share.mcode.io'],
  ['REGION:"cn"', 'REGION:"overseas"'],
  ['NEXT_PUBLIC_LOCALE="zh"', 'NEXT_PUBLIC_LOCALE="en"'],
];

function readHeader(file) {
  const fd = fs.openSync(file, 'r');
  const prefix = Buffer.alloc(16);
  fs.readSync(fd, prefix, 0, 16, 0);
  const sizeField = prefix.readUInt32LE(0);
  const headerSize = prefix.readUInt32LE(4);
  const jsonLength = prefix.readUInt32LE(12);
  if (sizeField !== 4) throw new Error('unexpected asar prefix');
  const json = Buffer.alloc(jsonLength);
  fs.readSync(fd, json, 0, jsonLength, 16);
  return { fd, header: JSON.parse(json.toString('utf8')), dataOffset: 8 + headerSize };
}

// Flatten header entries that own payload bytes; link/unpacked entries live
// outside the archive and are left untouched.
function collectPacked(root) {
  const packed = [];
  (function walk(node, base) {
    for (const [name, entry] of Object.entries(node.files || {})) {
      const rel = base ? `${base}/${name}` : name;
      if (entry.files) walk(entry, rel);
      else if (!entry.link && !entry.unpacked) packed.push({ rel, entry });
    }
  })(root, '');
  return packed;
}

function readEntry(fd, dataOffset, entry) {
  const size = Number(entry.size);
  const buf = Buffer.alloc(size);
  let pos = Number(entry.offset);
  let left = size;
  while (left > 0) {
    const n = fs.readSync(fd, buf, size - left, left, dataOffset + pos);
    if (n === 0) throw new Error(`short read at ${pos} (${size} bytes expected)`);
    pos += n;
    left -= n;
  }
  return buf;
}

let patched = 0;
let regionModuleSeen = 0;
let regionFlagFlipped = 0;
let regionAlreadyOverseas = 0;

function patchIntl(rel, source) {
  let out = source;
  for (const [from, to] of INTL_REPLACEMENTS) {
    if (out.includes(from)) out = out.split(from).join(to);
  }
  // Up to 3.1.11 the Windows installer carried a duplicated region module
  // (webpack module 58291) exporting a1/isOverseas; the overseas build needs
  // that flag flipped. Since 3.1.12 the region comes from the channel-specific
  // installer, and 3.1.27 reuses webpack id 58291 for the platform constants
  // module, so only an a1 export marks the legacy region module.
  const start = out.indexOf('58291:function');
  const legacyA1 = start < 0 ? null : out.slice(start, start + 1200).match(/a1:function\(\)\{return (\w+)\}/);
  if (legacyA1) {
    regionModuleSeen++;
    const match = legacyA1;
    const name = match[1];
    const assign = new RegExp(`(?<![\\w$])${name}=!(\\d)`);
    const found = assign.exec(out.slice(start));
    if (!found) throw new Error(`a1 assignment not found in ${rel}`);
    if (found[1] === '0') {
      regionAlreadyOverseas++;
    } else if (found[1] === '1') {
      const idx = start + found.index;
      out = out.slice(0, idx) + `${name}=!0` + out.slice(idx + name.length + 3);
      regionFlagFlipped++;
    } else {
      throw new Error(`unexpected a1 assignment in ${rel}`);
    }
  }
  if (out !== source) patched++;
  return out;
}

function patchPackageName(rel, source) {
  const pkg = JSON.parse(source);
  pkg.name = mode === 'intl' ? 'minimax-code-intl' : 'minimax-code-cn';
  patched++;
  return `${JSON.stringify(pkg, null, 2)}\n`;
}

// Electron 在 Linux 上不会触发 Tray 的 right-click 事件，popUpContextMenu()
// 也不可用（仅 macOS/Windows），上游只靠 right-click 弹出的“打开小窗/退出”
// 菜单因此永远打不开，托盘图标只能靠 kill 结束。Linux 必须改用
// setContextMenu()，StatusNotifierItem/AppIndicator 才会暴露菜单。
const TRAY_ORIGINAL = `    // Don't use setContextMenu — it intercepts left-click on macOS
    t.setContextMenu(null);
    t.on('click', () => {
        (0, window_1.bringToFront)();
    });
    t.on('right-click', () => {
        t.popUpContextMenu(createContextMenu());
    });`;

const TRAY_PATCHED = `    if (process.platform === 'linux') {
        t.setContextMenu(createContextMenu());
        t.on('click', () => {
            (0, window_1.bringToFront)();
        });
    }
    else {
        // Don't use setContextMenu — it intercepts left-click on macOS
        t.setContextMenu(null);
        t.on('click', () => {
            (0, window_1.bringToFront)();
        });
        t.on('right-click', () => {
            t.popUpContextMenu(createContextMenu());
        });
    }`;

function patchTray(rel, source) {
  const hits = source.split(TRAY_ORIGINAL).length - 1;
  if (hits !== 1) {
    throw new Error(`tray patch point count ${hits} in ${rel}`);
  }
  patched++;
  return source.replace(TRAY_ORIGINAL, TRAY_PATCHED);
}

// 3.1.27 起主进程入口换成 esbuild 打包的 dist/main/bundle/index.cjs，
// dist/main/modules/tray/index.js 只剩没人加载的源码副本：只改后者的话
// 运行时仍是上游的 setContextMenu(null)，托盘菜单为空、关闭窗口后无法退出。
const TRAY_BUNDLE_ORIGINAL = `  t.setContextMenu(null);
  t.on("click", () => {
    bringToFront();
  });
  t.on("right-click", () => {
    t.popUpContextMenu(createContextMenu());
  });`;

const TRAY_BUNDLE_PATCHED = `  if (process.platform === "linux") {
    t.setContextMenu(createContextMenu());
    t.on("click", () => {
      bringToFront();
    });
    return;
  }
  t.setContextMenu(null);
  t.on("click", () => {
    bringToFront();
  });
  t.on("right-click", () => {
    t.popUpContextMenu(createContextMenu());
  });`;

function patchTrayBundle(rel, source) {
  const hits = source.split(TRAY_BUNDLE_ORIGINAL).length - 1;
  if (hits !== 1) {
    throw new Error(`tray bundle patch point count ${hits} in ${rel}`);
  }
  patched++;
  return source.replace(TRAY_BUNDLE_ORIGINAL, TRAY_BUNDLE_PATCHED);
}

function main() {
  const { fd, header, dataOffset } = readHeader(asarPath);
  const packed = collectPacked(header);

  for (const item of packed) {
    const isJs = /\.(js|mjs|cjs)$/.test(item.rel);
    const isEnv = item.rel === '.env.local';
    const isPkg = item.rel === 'package.json';
    if (!isJs && !isEnv && !isPkg) continue;

    const buf = readEntry(fd, dataOffset, item.entry);
    const source = buf.toString('utf8');
    let out = source;
    if (isPkg) out = patchPackageName(item.rel, source);
    else if (mode === 'intl' && (isEnv || isJs)) out = patchIntl(item.rel, source);
    if (item.rel === 'dist/main/modules/tray/index.js') out = patchTray(item.rel, out);
    if (item.rel === 'dist/main/bundle/index.cjs') out = patchTrayBundle(item.rel, out);
    if (out !== source) {
      item.patched = Buffer.from(out, 'utf8');
    } else if (mode === 'intl' && isEnv) {
      // Already-overseas builds need no rewrite; keep the entry marked so the
      // post-check below can verify its contents.
      item.patched = Buffer.from(out, 'utf8');
    }
  }

  const pkgItem = packed.find((i) => i.rel === 'package.json');
  if (!pkgItem || !pkgItem.patched) {
    throw new Error('package.json was not rewritten (asar layout changed)');
  }

  const trayItem = packed.find((i) => i.rel === 'dist/main/modules/tray/index.js');
  if (trayItem && !trayItem.patched) {
    throw new Error('tray module was not patched (asar layout changed)');
  }

  // 实际被 electron 加载的入口必须带上托盘补丁，否则托盘菜单又会消失。
  const mainRel = JSON.parse(pkgItem.patched.toString('utf8')).main.replace(/^\.\//, '');
  const mainItem = packed.find((i) => i.rel === mainRel);
  if (!mainItem || !mainItem.patched) {
    throw new Error(`main entry ${mainRel} was not patched (tray menu would be empty)`);
  }

  if (mode === 'intl') {
    if (regionModuleSeen > 0 && regionFlagFlipped === 0 && regionAlreadyOverseas === 0) {
      throw new Error('region module (58291) found but neither flipped nor overseas');
    }
    const envItem = packed.find((i) => i.rel === '.env.local');
    if (!envItem || !envItem.patched) throw new Error('.env.local missing from the payload');
    const envText = envItem.patched.toString('utf8');
    // 3.1.27 的 .env.local 不再列 agent 端点，只保留业务域名、登录与 WebSocket。
    if (!envText.includes('NEXT_PUBLIC_DOMAIN_URL="https://code.minimax.io"')) {
      throw new Error('.env.local still points at the cn domain');
    }
    if (envText.includes('minimax.cn')) {
      throw new Error('.env.local still references minimax.cn endpoints');
    }
    // 3.1.27 dropped the isOverseas export and derives the region from the
    // build-time REGION constant in every chunk; make sure none survived.
    const stillCn = packed.filter(
      (i) => i.patched && i.patched.toString('utf8').includes('REGION:"cn"'));
    if (stillCn.length) {
      throw new Error(`REGION:"cn" left in ${stillCn.map((i) => i.rel).join(', ')}`);
    }
  }

  // Recompute every packed offset in header order, dropping stale integrity
  // hashes for the entries whose bytes changed.
  let offset = 0;
  for (const item of packed) {
    item.srcOffset = Number(item.entry.offset);
    item.srcSize = Number(item.entry.size);
    if (item.patched) {
      delete item.entry.integrity;
      item.entry.offset = String(offset);
      item.entry.size = item.patched.length;
      offset += item.patched.length;
    } else {
      item.entry.offset = String(offset);
      offset += item.srcSize;
    }
  }

  const json = Buffer.from(JSON.stringify(header), 'utf8');
  const J = json.length;
  const padded = (4 + J + 3) & ~3;
  const padding = padded - (4 + J);
  const headerSize = padded + 4;

  const prefix = Buffer.alloc(16);
  prefix.writeUInt32LE(4, 0);
  prefix.writeUInt32LE(headerSize, 4);
  prefix.writeUInt32LE(headerSize - 4, 8);
  prefix.writeUInt32LE(J, 12);

  const tmp = `${asarPath}.patch-region.tmp`;
  const out = fs.openSync(tmp, 'w');
  fs.writeSync(out, prefix);
  fs.writeSync(out, json);
  if (padding > 0) fs.writeSync(out, Buffer.alloc(padding));

  const chunkSize = 4 * 1024 * 1024;
  const buf = Buffer.alloc(chunkSize);
  for (const item of packed) {
    if (item.patched) {
      fs.writeSync(out, item.patched);
      continue;
    }
    let pos = item.srcOffset;
    let left = item.srcSize;
    while (left > 0) {
      const n = fs.readSync(fd, buf, 0, Math.min(chunkSize, left), dataOffset + pos);
      fs.writeSync(out, buf, 0, n);
      pos += n;
      left -= n;
    }
  }
  fs.fsyncSync(out);
  fs.closeSync(out);
  fs.closeSync(fd);
  fs.chmodSync(tmp, 0o644);
  fs.renameSync(tmp, asarPath);

  console.log(`patched ${patched} packed entry(s) for ${mode} (region modules: ${regionModuleSeen}, flipped: ${regionFlagFlipped}, already overseas: ${regionAlreadyOverseas})`);
}

try {
  main();
} catch (err) {
  console.error(`error: patch-region: ${err.message}`);
  process.exit(1);
}
