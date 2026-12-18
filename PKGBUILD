# Maintainer: lzsnyy <710080675@qq.com>
#
# TaroBird 官方发布包（headless Host + 内置 Web 客户端）。
#
# 上游没有 Linux 桌面 App：macOS / Windows 是桌面端，Linux 只支持用 Node CLI
# 跑 Host，浏览器直连它自带的 Web 客户端。官方发布的 tgz 已经包含编译好的
# dist/ 与 client/dist/，但不含 node_modules，因此这里按包内 npm-shrinkwrap.json
# 安装生产依赖。
#
# 依赖里 sqlite3 是原生模块，会在构建时用 node-gyp 编译；node-pty 为可选依赖，
# 其预编译包已覆盖 linux-x64 / linux-arm64。npm 12 默认拦截依赖的安装脚本，
# 构建时向 package.json 写入 allowScripts 放行这两个包，避免得到缺 .node 的包。

pkgname=tarobird
pkgver=1.11.5
pkgrel=1
pkgdesc='TaroBird — self-hosted agentic development environment with a chat-style web client (headless host)'
arch=('x86_64' 'aarch64')
url='https://github.com/cloveric/tarobird'
license=('AGPL-3.0-only')
depends=('gcc-libs' 'glibc' 'nodejs' 'xdg-utils')
makedepends=('gcc' 'make' 'npm' 'python')
provides=('tarobot')
conflicts=('tarobot')
options=('!strip')

source=(
  "tarobird-${pkgver}.tgz::https://github.com/cloveric/tarobird/releases/download/v${pkgver}/tarobird-${pkgver}.tgz"
  'tarobot.sh'
  'tarobird.desktop'
  'tarobird-launch.sh'
)
sha256sums=(
  '1f38325de25d345a052d26ee3f27f27c84fd5293e8a5c8843a595a438a21fc01'
  620f935031473c76e624301157227c2c5c8bd9151ceb5cc61058e8854fe82fa4
  be2c5296fc7e405c34ccf62e1adb505ef693d7fbc851acd8eab26e745781bc69
  ada7c65d27fed5cfab459ca85bdf342e1c21b182792d5a738db62239354b6700
)

build() {
  cd "${srcdir}/package"

  # npm preserves the caller's umask; pin it so no 0600 files are produced.
  umask 022

  # npm 12 只允许 package.json 中显式放行的依赖执行安装脚本。
  node --input-type=commonjs - <<'NODE'
const fs = require('node:fs');
const pkg = JSON.parse(fs.readFileSync('package.json', 'utf8'));
pkg.allowScripts = { sqlite3: true, 'node-pty': true };
fs.writeFileSync('package.json', JSON.stringify(pkg, null, 2));
NODE

  export npm_config_cache="${srcdir}/npm-cache"
  export npm_config_audit=false
  export npm_config_fund=false
  export npm_config_update_notifier=false

  npm install --omit=dev --no-audit --no-fund

  # 原生模块必须真的可用，否则构建失败而不是产出静默损坏的包。
  node --input-type=commonjs -e "require('sqlite3'); require('node-pty')"
  node bin/tarobot.mjs --help > /dev/null
}

package() {
  cd "${srcdir}/package"

  install -dm755 "${pkgdir}/usr/lib/tarobird"
  cp -a . "${pkgdir}/usr/lib/tarobird/"

  # npm keeps the build environment's umask, which can leave 0600/0700 files
  # that a normal user cannot read (the host CLI then dies with EACCES).
  chmod -R a+rX "${pkgdir}/usr/lib/tarobird"

  install -Dm644 LICENSE \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm755 "${srcdir}/tarobot.sh" "${pkgdir}/usr/bin/tarobot"
  ln -s tarobot "${pkgdir}/usr/bin/tarobird"

  # Upstream has no Linux desktop app: Linux support is this headless host plus
  # the bundled web client. The launcher starts the host when needed, issues a
  # one-time browser pairing link and opens it in the default browser.
  install -Dm755 "${srcdir}/tarobird-launch.sh" \
    "${pkgdir}/usr/bin/tarobird-launch"
  local _icons=("${srcdir}/package"/client/dist/assets/tarobot-*.png)
  if (( ${#_icons[@]} != 1 )); then
    echo "error: expected one tarobot logo, found ${#_icons[@]}" >&2
    return 1
  fi
  install -Dm644 "${_icons[0]}" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/tarobird.png"
  install -Dm644 "${srcdir}/tarobird.desktop" \
    "${pkgdir}/usr/share/applications/tarobird.desktop"

  if ! grep -qx 'Exec=tarobird-launch' \
    "${pkgdir}/usr/share/applications/tarobird.desktop" ||
    [[ ! -x "${pkgdir}/usr/bin/tarobird-launch" ]] ||
    [[ ! -r "${pkgdir}/usr/share/icons/hicolor/256x256/apps/tarobird.png" ]]; then
    echo "error: desktop entry, launcher or icon missing" >&2
    return 1
  fi
}
