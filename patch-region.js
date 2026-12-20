#!/usr/bin/env node
// 将 Kimi Code 的区域判定函数替换为固定常量，并隔离两个版本的配置目录。
// 用法: node patch-region.js <asar-extract-dir> <mainland-cn|global> <app-name>

const fs = require('fs');
const path = require('path');

const root = process.argv[2];
const region = process.argv[3];
const appName = process.argv[4];

if (!root || !['mainland-cn', 'global'].includes(region) || !appName) {
  console.error('usage: patch-region.js <dir> <mainland-cn|global> <app-name>');
  process.exit(1);
}

const outDir = path.join(root, 'out');
const jsFiles = () =>
  fs
    .readdirSync(outDir)
    .filter((file) => file.endsWith('.cjs') || file.endsWith('.js'))
    .map((file) => path.join(outDir, file));

// 1. 配置目录隔离：Electron 用 package.json 的 name 推导 userData 路径，
//    国际版和国内版共用同一名称会互相覆盖登录态。
const pkgPath = path.join(root, 'package.json');
const pkg = JSON.parse(fs.readFileSync(pkgPath, 'utf8'));
pkg.name = appName;
// Electron 在 Linux 上用 desktopName 推导 WM_CLASS（Wayland 的 app_id 也用它），
// 两版沿用上游的 kimi-code.desktop 会导致窗口被任务栏合并到同一个应用。
pkg.desktopName =
  region === 'mainland-cn' ? 'kimi-code-cn.desktop' : 'kimi-code-intl.desktop';
fs.writeFileSync(pkgPath, JSON.stringify(pkg, null, 2) + '\n');

// 2. 区域判定函数按环境变量、登录态、区域标记和默认值依次判定，这里整体替换
//    为常量。1.3.4 起该函数被压缩成 Gt，函数体从 env 读取 KIMI_CODE_OAUTH_HOST。
//    同名压缩函数可能出现在别的产物体里，因此以签名加首个 return 一起定位。
const regionPattern =
  /function ([A-Za-z_$][\w$]*)\(e\)\{let t=e\.env\?\?process\.env,n=t\.KIMI_CODE_OAUTH_HOST\?\?t\.KIMI_OAUTH_HOST;if\(n!==void 0&&n\.length>0\)return\{region:/;
const regionCandidates = [];
for (const filePath of jsFiles()) {
  const source = fs.readFileSync(filePath, 'utf8');
  if (regionPattern.test(source)) regionCandidates.push({ filePath, source });
}

if (regionCandidates.length !== 1) {
  console.error(`区域判定函数候选数量异常: ${regionCandidates.length}`);
  process.exit(1);
}

const target = regionCandidates[0];
const match = target.source.match(regionPattern);
const start = match.index;
const next = target.source.indexOf('function ', start + match[0].length);
if (next < 0) {
  console.error('未找到区域判定函数之后的函数，补丁位置异常');
  process.exit(1);
}

const replacement = `function ${match[1]}(e){return{region:\`${region}\`,source:\`env\`}}`;
const patched =
  target.source.slice(0, start) + replacement + target.source.slice(next);
fs.writeFileSync(target.filePath, patched);
console.log(
  `patched ${path.basename(target.filePath)}: region=${region}, name=${appName}`
);

// 3. 国内版改用独立的自定义协议：两版都注册 kimi-code:// 时，xdg 无法确定
//    由哪个包处理深链，打开链接会落到随机一版。这里把注册常量与回调协议
//    判断一起改成 kimi-code-cn，与国际版彻底分离。
if (region === 'mainland-cn') {
  // 1.6.0 起声明写成 const X=`kimi-code`,Y=...（逗号续接），故终结符放宽为 ; 或 ,
  const schemePattern = /const ([A-Za-z_$][\w$]*)=`kimi-code`(?=([;,]))/g;
  let schemePatched = 0;
  let protocolPatched = 0;
  for (const filePath of jsFiles()) {
    let source = fs.readFileSync(filePath, 'utf8');
    // 1.7.0 的深链判定改成 `t.protocol!==`kimi-code:` && ...`，两种比较都要统计。
    const protocolChecks = [
      'protocol===`kimi-code:`',
      'protocol!==`kimi-code:`',
    ];
    const protocols = protocolChecks.reduce(
      (n, needle) => n + source.split(needle).length - 1,
      0
    );
    // 协议常量只在真正做 protocol 判定的文件里改：1.6.0 的配置模块里另有
    // 同名常量（`managed:kimi-code` / `oauth/kimi-code` 旁边），改动会破坏配置。
    if (protocols === 0) continue;
    const schemes = source.match(schemePattern) || [];
    source = source.replace(
      schemePattern,
      (_all, name) => `const ${name}=\`kimi-code-cn\``
    );
    for (const needle of protocolChecks) {
      source = source
        .split(needle)
        .join(needle.replace('`kimi-code:`', '`kimi-code-cn:`'));
    }
    fs.writeFileSync(filePath, source);
    schemePatched += schemes.length;
    protocolPatched += protocols;
    console.log(
      `patched ${path.basename(filePath)}: scheme=kimi-code-cn (${schemes.length} register, ${protocols} check)`
    );
  }
  if (schemePatched !== 1 || protocolPatched === 0) {
    console.error(
      `协议补丁数量异常: register=${schemePatched}, check=${protocolPatched}`
    );
    process.exit(1);
  }
}

// 4. 加载链自检：区域判定函数被压缩后放在 out/ 里按内容哈希命名的分片，
//    只有从 package.json 的 main 出发沿 require/import 可达时才会真正执行。
//    上游改分片引用方式后，补丁可能落进没人加载的死文件，而构建依然“成功”。
const modules = new Map(
  jsFiles().map((file) => [path.relative(root, file).split(path.sep).join('/'), file])
);
const mainRel = pkg.main.replace(/^\.\//, '');
if (!modules.has(mainRel)) {
  console.error(`package.json 的 main 不在 out/ 中: ${mainRel}`);
  process.exit(1);
}

const specifierRe =
  /(?:require|import)\s*\(\s*["'`](\.[^"'`]*)["'`]\s*\)|(?:from|import)\s*["'`](\.[^"'`]*)["'`]/g;
function resolveSpecifier(fromRel, spec) {
  const parts = fromRel.split('/').slice(0, -1).concat(spec.split('/'));
  const out = [];
  for (const part of parts) {
    if (part === '.' || part === '') continue;
    if (part === '..') out.pop();
    else out.push(part);
  }
  return out.join('/');
}

const reachable = new Map();
const queue = [mainRel];
while (queue.length) {
  const rel = queue.shift();
  if (reachable.has(rel)) continue;
  const file = modules.get(rel);
  if (!file) continue;
  const source = fs.readFileSync(file, 'utf8');
  reachable.set(rel, source);
  for (const match of source.matchAll(specifierRe)) {
    const base = resolveSpecifier(rel, match[1] || match[2]);
    const next = [base, `${base}.cjs`, `${base}.js`, `${base}.mjs`, `${base}/index.cjs`]
      .find((candidate) => modules.has(candidate) && !reachable.has(candidate));
    if (next) queue.push(next);
  }
}

const targetRel = path.relative(root, target.filePath).split(path.sep).join('/');
if (!reachable.has(targetRel)) {
  console.error(
    `区域补丁落在 ${targetRel}，但它不在 ${mainRel} 的加载链上` +
      `（可达 ${reachable.size} 个模块），补丁不会生效`
  );
  process.exit(1);
}
console.log(
  `加载链自检: ${targetRel} 可从 ${mainRel} 到达（${reachable.size} 个模块）`
);

// 国内版的自定义协议必须由主进程注册，否则 xdg 仍会把 kimi-code:// 交给国际版。
if (region === 'mainland-cn') {
  const schemeRegistered = [...reachable].some(([, source]) =>
    source.includes('kimi-code-cn:')
  );
  if (!schemeRegistered) {
    console.error(`自定义协议 kimi-code-cn 不在 ${mainRel} 的加载链上`);
    process.exit(1);
  }
}
