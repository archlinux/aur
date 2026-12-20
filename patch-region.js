#!/usr/bin/env node
// 把 Kimi Work 的区域判定固定为常量，并让资源目录不再依赖系统 Electron 的
// resourcesPath，从而两个版本可以各自安装到独立的 /opt 前缀。
// 用法: node patch-region.js <asar-extract-dir> <china|overseas> <app-name>

const fs = require('fs');
const path = require('path');

const root = process.argv[2];
const region = process.argv[3];
const appName = process.argv[4];

if (!root || !['china', 'overseas'].includes(region) || !appName) {
  console.error('usage: patch-region.js <dir> <china|overseas> <app-name>');
  process.exit(1);
}

const pkgPath = path.join(root, 'package.json');
const pkg = JSON.parse(fs.readFileSync(pkgPath, 'utf8'));
pkg.name = appName;
// Electron 用 desktopName 推导 Linux 的 WM_CLASS / Wayland app_id。
// 两版沿用上游的 com.moonshot.kimichat 会被任务栏合并成同一个应用。
pkg.desktopName =
  region === 'china' ? 'kimi-work-cn.desktop' : 'kimi-work-intl.desktop';
fs.writeFileSync(pkgPath, JSON.stringify(pkg, null, 2) + '\n');

const mainPath = path.join(root, pkg.main);
let source = fs.readFileSync(mainPath, 'utf8');

// 每个补丁点都要求唯一命中，上游改结构时让构建失败而不是静默跳过。
function replaceOnce(re, replacement, label) {
  const hits = [...source.matchAll(re)];
  if (hits.length !== 1) {
    console.error(`${label}补丁点数量异常: ${hits.length}`);
    process.exit(1);
  }
  source = source.replace(re, replacement);
}

// 1. 区域判定 getter：原实现依次返回手动设置、设备区域和上次生效值。
//    直接固定成常量，后续所有域名/环境判断都会拿到同一个区域。
//    同时记下设备区域变量名，供下面的设备区域 getter 使用。
let deviceVar = null;
replaceOnce(
  /function (_0x[0-9a-f]+)\(\) \{\n  if \((_0x[0-9a-f]+)\) return \2;\n  if \((_0x[0-9a-f]+)\) return \3;\n  return (_0x[0-9a-f]+);\n\}/g,
  (match, name, manualVar, devVar) => {
    deviceVar = devVar;
    return `function ${name}() {\n  return "${region}";\n}`;
  },
  '区域判定函数'
);

// 1b. 设备/账号区域 getter：登录页 URL 与认证流程直接读设备/账号上报的区域，
//     不经过上面的判定函数；不固定它，zh-CN 机器上的 intl 包在登录前仍会拿到
//     china 的登录域名。3.2.30 里该函数体只有一行 return。
replaceOnce(
  new RegExp(`function (_0x[0-9a-f]+)\\(\\) \\{\\n  return ${deviceVar};\\n\\}`, 'g'),
  (match, name) => `function ${name}() {\n  return "${region}";\n}`,
  '设备区域 getter'
);

// 2. 启动时恢复 RegionState 的种子值。初始化函数会把持久化的
//    manual/lastEffective 读进模块变量，KimiEnv 直接使用 lastEffective 选择
//    域名，不经过上面的 getter；不覆盖这里，zh-CN 机器上的 intl 包仍会被
//    locale 播撒成 china，en-US 机器上的 cn 包会被播撒成 overseas。
//    3.2.33 起字符串表 id 又变了，且同样的“读两个键”赋值在全文出现 34 次，
//    所以锚定到“const state = X(dec)(); 再连续读两个键”的完整形态（唯一）。
replaceOnce(
  /(const (_0x[0-9a-f]+) = _0x[0-9a-f]+\[(_0x[0-9a-f]+)\(\d+\)\]\(\);\n  )(_0x[0-9a-f]+) = \2\[\3\(\d+\)\], (_0x[0-9a-f]+) = \2\[\3\(\d+\)\];/g,
  (match, prefix, storeVar, decoder, manualVar, lastVar) =>
    `${prefix}${manualVar} = null, ${lastVar} = "${region}";`,
  '区域状态种子'
);

// 3. 默认关闭 launcher 全局快捷键：Linux/Wayland 下注册 Ctrl+Shift+Space 会
//    触发 XDG GlobalShortcuts portal，GNOME 随即弹出 “Add Keyboard Shortcut”。
//    用户仍可在设置里主动开启该项。
replaceOnce(
  /"launcherEnabled": !!\[\], "launcherShortcut": /g,
  '"launcherEnabled": ![], "launcherShortcut": ',
  'launcherEnabled 默认值'
);

// 未写入过设置时原逻辑按 `!== false` 视为开启，必须同时改为仅在显式 true 时开启。
replaceOnce(
  /"launcherEnabled": ([^,\n]+) !== !\[\],/g,
  '"launcherEnabled": $1 === !![],',
  'launcherEnabled 读取逻辑'
);

// 4. 资源路径：Electron 的 process.resourcesPath 指向系统 electron43，
//    这里改为优先读取 KIMI_WORK_RESOURCES（由包装脚本指向独立的 /opt 前缀）。
//    resourcesPath 由 "resourcesPath": process[dec(id)] 这个对象字面量读出，
//    3.2.33 的 id 与 3.2.30 不同，且同一个数字在别的解码器里可能表示 cwd，
//    所以从字面量本身解析出解码器与 id，再替换该组合。
const resourcesAnchor = source.match(/"resourcesPath": process\[(_0x[0-9a-f]+)\((\d+)\)\]/);
if (!resourcesAnchor) {
  console.error('resourcesPath 补丁点数量异常: 0');
  process.exit(1);
}
const resourcesPathRe = new RegExp(
  `process\\[${resourcesAnchor[1]}\\(${resourcesAnchor[2]}\\)\\]`,
  'g'
);
const resourcesPathHits = source.match(resourcesPathRe) || [];
if (resourcesPathHits.length === 0) {
  console.error('resourcesPath 补丁点数量异常: 0');
  process.exit(1);
}
source = source.replace(
  resourcesPathRe,
  `(process.env["KIMI_WORK_RESOURCES"] || process[${resourcesAnchor[1]}(${resourcesAnchor[2]})])`
);
source = source.replace(
  /process\["resourcesPath"\]/g,
  '(process.env["KIMI_WORK_RESOURCES"] || process["resourcesPath"])'
);

// 5. 窗口类名：3.2.30 里运行时会用 appId 推导 desktop 文件名并调用
//    app.setDesktopName()，覆盖 package.json 的 desktopName；3.2.33 删掉了
//    这段覆盖，desktopName 只来自 package.json（上面已写入）。若上游又加回来，
//    仍然按唯一命中把它固定成常量。
const desktopName =
  region === 'china' ? 'kimi-work-cn.desktop' : 'kimi-work-intl.desktop';
const desktopRe = /const (_0x[0-9a-f]+) = _0x[0-9a-f]+\["appId"\] \+ _0x[0-9a-f]+\(\d+\);/g;
const desktopHits = [...source.matchAll(desktopRe)];
if (desktopHits.length === 1) {
  source = source.replace(desktopRe, `const $1 = "${desktopName}";`);
} else if (desktopHits.length > 1) {
  console.error(`desktopName 运行时补丁点数量异常: ${desktopHits.length}`);
  process.exit(1);
} else {
  console.log('desktopName 运行时覆盖不存在，沿用 package.json 的 desktopName');
}

// 所有补丁点都改在 pkg.main 这个真正被 Electron 加载的文件里，最后再复核
// 关键特征，避免锚点匹配后又被后续替换覆盖、或上游结构调整时静默失效。
if (!source.includes(`return "${region}"`)) {
  console.error(`主进程入口缺少区域常量: ${pkg.main}`);
  process.exit(1);
}
if (!source.includes('KIMI_WORK_RESOURCES')) {
  console.error(`主进程入口缺少资源路径重写: ${pkg.main}`);
  process.exit(1);
}

fs.writeFileSync(mainPath, source);
console.log(`patched ${pkg.main}: region=${region}, name=${appName}`);
