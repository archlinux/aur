# Maintainer: mensylisir <710080675@qq.com>

pkgname=minimax-code-cn-bin
pkgver=3.1.27
pkgrel=1
_electron=42.11.16
pkgdesc='MiniMax Code 桌面应用（国内版），非官方 Linux 移植'
arch=('x86_64')
url='https://code.minimax.cn/'
license=('LicenseRef-proprietary')
depends=(
  'gtk3' 'nss' 'alsa-lib' 'libcups' 'libdrm' 'libx11' 'libxcb'
  'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxi'
  'libxkbcommon' 'libxrandr' 'mesa' 'libsecret'
  'libappindicator' 'libpulse' 'json-glib' 'wayland' 'systemd-libs' 'dbus'
  'libnotify'
)
makedepends=('7zip' 'unzip' 'nodejs' 'node-gyp' 'python' 'gcc' 'make')
optdepends=(
  'bubblewrap: 工具执行沙箱隔离'
  'libreoffice-fresh: PPTX 转 PDF/图片'
  'poppler: PDF 渲染与转换'
  'gnome-keyring: 系统密钥环支持'
)
options=('!strip' '!debug' '!lto')

source=(
  "minimax-code-${pkgver}.exe::https://filecdn.minimax.chat/public/minimax-agent-prod/release/MiniMax%20Code%20Setup%20${pkgver}-x64.exe"
  "electron-v${_electron}-linux-x64.zip::https://github.com/electron/electron/releases/download/v${_electron}/electron-v${_electron}-linux-x64.zip"
  "node-v${_electron}-headers.tar.gz::https://artifacts.electronjs.org/headers/dist/v${_electron}/node-v${_electron}-headers.tar.gz"
  'node-pty-1.1.0.tgz::https://registry.npmjs.org/node-pty/-/node-pty-1.1.0.tgz'
  'node-addon-api-7.1.1.tgz::https://registry.npmjs.org/node-addon-api/-/node-addon-api-7.1.1.tgz'
  'better-sqlite3-v12.11.1-electron-v146-linux-x64.tar.gz::https://github.com/WiseLibs/better-sqlite3/releases/download/v12.11.1/better-sqlite3-v12.11.1-electron-v146-linux-x64.tar.gz'
  'vscode-ripgrep-linux-x64-1.18.0.tgz::https://registry.npmjs.org/@vscode/ripgrep-linux-x64/-/ripgrep-linux-x64-1.18.0.tgz'
  'trycua-cua-driver-linux-x64-gnu-0.47.9.tgz::https://registry.npmjs.org/@trycua/cua-driver-linux-x64-gnu/-/cua-driver-linux-x64-gnu-0.47.9.tgz'
  'ubjs-node-linux-x64-gnu-0.31.0-3.tgz::https://registry.npmjs.org/@ubjs/node-linux-x64-gnu/-/node-linux-x64-gnu-0.31.0-3.tgz'
  'patch-region.js'
  'repack-asar.js'
  'minimax-code-cn.sh'
  'minimax-code-cn.desktop'
  'minimax-code-cn-16.png'
  'minimax-code-cn-22.png'
  'minimax-code-cn-24.png'
  'minimax-code-cn-32.png'
  'minimax-code-cn-48.png'
  'minimax-code-cn-64.png'
  'minimax-code-cn-128.png'
  'minimax-code-cn-256.png'
  'minimax-code-cn-512.png'
)
sha256sums=(
  '4fe1851d3208f1d1fb5bc68eb9f2a7dfaf8d412302c2e8b53d4de166b37da390'
  'e27e9ec78d12edc83c817a1454b706530c000eedd217f65aed2a5d9657ec1be0'
  '4cad5a9290c681202d92bd9e991dc1708b69df4c9c3bdcfd67a9ba1e0bdb2646'
  'c7517f19083ddcb05f276904680eb2b11a6b5ecab778b8e4e5685a6d645b3f60'
  'b10455d15a977c0cd17a1cb0eb679e03d939f8ef8d4302eb33e1f78dacc71f82'
  'e2021aeed80de4f15212525e30565756aaae790e68e3229df6d1345f43803221'
  '8cc06e25e29f9c258ee9a09eecd7707c1ea2e99d9e76151e53dbe39f8d6b4a09'
  'a7eb8773af875c30047d8df4c2e63840965ab1a17b173771f07eb65944696ee1'
  '08e05d837c6b3faefdd3e77ac3155c2654392a62d241961bcccc221f3783170a'
  '78f58436860c09a8f17a3f56f2c09e03e522af24e7c7a9b374159965359d496f'
  'ef50b80ae1d55a5f48c94db21cf74c3543723af4e89f85eb9d80c0900b1efdf1'
  'd825e277c4ae5591d66c59bd62159667de1a301f48c88de27423029aeb82d86a'
  '4316795aed0ca546c547698159d41234a6ed5f11570b1259e17858fb50d17fa6'
  'c2351a4e6f4811edb5298bea1c36624950b6c4b89f77738277d33c1fdc270c00'
  '2290df23922352bed8ecdd76889ced0f73da9a50cbba65f6976b3f3791b276a3'
  '6e5d1873225707a88f0cf54f498f6eab76e151c177597bd42e21f9b180615765'
  '27568a7a3e01e5f4c608ec6916b27136b8c7068303f2d69de9d735be614cdb03'
  '9c257c0fc42a42a717c157dfb84a4322ce161f82e3093b0545f5d555ad29bb8a'
  'e18ed0ce8bec750eb6ee815f7313417ea1e4bc703415623cb2d4cc02f6d66482'
  'c9d54f9f3aaeda3f4dee6ffdcb4ddea13204aa37d575adc783c1118466dc02e1'
  '6d43f09780bb30d6e05498d3f1087b0d0b4d86913ab43b75df6b0116da690dd3'
  'f6f4197d5453a04a9a61e7393447e7b33b6e017d07c251959c689e4b369d7d49'
)

noextract=(
  "minimax-code-${pkgver}.exe"
  "electron-v${_electron}-linux-x64.zip"
  "node-v${_electron}-headers.tar.gz"
  'node-pty-1.1.0.tgz'
  'node-addon-api-7.1.1.tgz'
  'better-sqlite3-v12.11.1-electron-v146-linux-x64.tar.gz'
  'vscode-ripgrep-linux-x64-1.18.0.tgz'
  'trycua-cua-driver-linux-x64-gnu-0.47.9.tgz'
  'ubjs-node-linux-x64-gnu-0.31.0-3.tgz'
)

pkg_extract() {
  local tgz=$1 dest=$2 tmp
  tmp=$(mktemp -d)
  tar -xzf "$tgz" -C "$tmp" --strip-components=1
  install -dm755 "$dest"
  cp -a "$tmp/." "$dest/"
  # cp -a 会把 mktemp 的 0700 套到目标目录上，普通用户将无法进入。
  chmod 755 "$dest"
  find "$dest" -type d -exec chmod 755 {} +
  rm -rf "$tmp"
}

prepare() {
  cd "$srcdir"
  # 重复构建时必须先清掉旧的解包结果，否则 patch-region 会作用在已打补丁的 asar 上。
  rm -rf "$srcdir/nsis" "$srcdir/payload"
  # 7z 在部分环境不会自建 -o 指定的输出目录，先显式建好，否则解包以 errno=2 失败。
  install -dm755 "$srcdir/nsis" "$srcdir/payload"
  7z x -y -o"$srcdir/nsis" "minimax-code-${pkgver}.exe" >/dev/null || return 1
  7z x -y -mmt=1 -o"$srcdir/payload" "$srcdir/nsis/\$PLUGINSDIR/app-64.7z" >/dev/null || return 1
  node "$srcdir/patch-region.js" "$srcdir/payload/resources/app.asar" cn
}

build() {
  cd "$srcdir"
  rm -rf "$srcdir/stage"
  install -dm755 "$srcdir/stage"
  unzip -q "$srcdir/electron-v${_electron}-linux-x64.zip" -d "$srcdir/stage"
  mv "$srcdir/stage/electron" "$srcdir/stage/minimax-code-cn"
  rm -f "$srcdir/stage/chrome-sandbox" "$srcdir/stage/resources/default_app.asar"

  cp "$srcdir/payload/resources/app.asar" "$srcdir/stage/resources/app.asar"
  cp -a "$srcdir/payload/resources/app.asar.unpacked" "$srcdir/stage/resources/app.asar.unpacked"
  cp -a "$srcdir/payload/resources/resources" "$srcdir/stage/resources/resources"
  rm -f "$srcdir/stage/resources/app-update.yml"

  local nm="$srcdir/stage/resources/app.asar.unpacked/node_modules"
  # Drop the Windows/macOS binaries that shipped in the upstream payload.
  find "$nm" -maxdepth 3 -type d \( -name '*win32*' -o -name '*darwin*' \) -prune -exec rm -rf {} +
  rm -rf "$nm/@earendil-works/pi-tui/native"
  rm -rf "$nm/node-pty/prebuilds"
  rm -rf "$nm/@minimax/mcode-sandbox-runtime/vendor/srt-win"
  find "$nm" -type f \( -name '*.exe' -o -name '*.dll' \) -delete
  # resources 下只有 win32-x64 目录，Linux 不可执行，直接移除。
  find "$srcdir/stage/resources/resources" -type d -name 'win32-x64' -prune -exec rm -rf {} +

  # Linux replacements for the unpacked native modules.
  pkg_extract "$srcdir/vscode-ripgrep-linux-x64-1.18.0.tgz" "$nm/@vscode/ripgrep-linux-x64"
  pkg_extract "$srcdir/trycua-cua-driver-linux-x64-gnu-0.47.9.tgz" "$nm/@trycua/cua-driver-linux-x64-gnu"
  pkg_extract "$srcdir/ubjs-node-linux-x64-gnu-0.31.0-3.tgz" "$nm/@ubjs/node-linux-x64-gnu"

  mkdir -p "$srcdir/bs3"
  tar -xzf "$srcdir/better-sqlite3-v12.11.1-electron-v146-linux-x64.tar.gz" -C "$srcdir/bs3"
  install -dm755 "$nm/better-sqlite3/build/Release"
  cp "$srcdir/bs3/build/Release/better_sqlite3.node" "$nm/better-sqlite3/build/Release/better_sqlite3.node"

  # node-pty has no Linux prebuilt for these Electron headers; build from source.
  local pty="$srcdir/build-node-pty" hdrs="$srcdir/build-headers"
  pkg_extract "$srcdir/node-pty-1.1.0.tgz" "$pty"
  pkg_extract "$srcdir/node-addon-api-7.1.1.tgz" "$pty/node_modules/node-addon-api"
  install -dm755 "$hdrs"
  tar -xzf "$srcdir/node-v${_electron}-headers.tar.gz" -C "$hdrs"
  (
    cd "$pty"
    node-gyp rebuild --nodedir="$hdrs/node_headers" --target_arch=x64 --release
  ) >"$srcdir/node-pty-build.log" 2>&1 || {
    tail -n 40 "$srcdir/node-pty-build.log" >&2
    return 1
  }
  install -dm755 "$nm/node-pty/build/Release"
  cp "$pty/build/Release/pty.node" "$nm/node-pty/build/Release/pty.node"
  find "$nm" -type f -name '*.node' -exec chmod 755 {} +

  node "$srcdir/repack-asar.js" "$srcdir/stage/resources/app.asar" \
    "$srcdir/stage/resources/app.asar.unpacked"
}

package() {
  install -dm755 "$pkgdir/opt"
  cp -a "$srcdir/stage" "$pkgdir/opt/minimax-code-cn"

  install -Dm755 "$srcdir/minimax-code-cn.sh" "$pkgdir/usr/bin/minimax-code-cn"
  install -Dm644 "$srcdir/minimax-code-cn.desktop" \
    "$pkgdir/usr/share/applications/minimax-code-cn.desktop"

  local size
  for size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "$srcdir/minimax-code-cn-${size}.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/minimax-code-cn.png"
  done

  install -Dm644 "$srcdir/stage/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron"
  install -Dm644 "$srcdir/stage/LICENSES.chromium.html" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
