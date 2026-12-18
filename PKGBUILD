# Maintainer: mensylisir <710080675@qq.com>

pkgname=minimax-code-intl-bin
pkgver=3.1.27
pkgrel=1
_electron=42.11.16
pkgdesc='MiniMax Code 桌面应用（国际版），非官方 Linux 移植'
arch=('x86_64')
url='https://code.minimax.io/'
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

# The installer bundles Electron 42.11.16; the runtime is replaced with the
# official build of the same version so native modules rebuild against matching
# headers. Upstream republishes installers in place, so the checksum below is
# the only thing that changes between identical pkgver builds.
# Since 3.1.14 the download page on code.minimax.io offers the same installer on
# both filecdn.minimax.chat and file.cdn.minimax.io; the latter is unreachable
# from mainland China, so the reachable official mirror is used here.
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
  'minimax-code-intl.sh'
  'minimax-code-intl.desktop'
  'minimax-code-intl-16.png'
  'minimax-code-intl-22.png'
  'minimax-code-intl-24.png'
  'minimax-code-intl-32.png'
  'minimax-code-intl-48.png'
  'minimax-code-intl-64.png'
  'minimax-code-intl-128.png'
  'minimax-code-intl-256.png'
  'minimax-code-intl-512.png'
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
  'd005faf11535c33fdcc89df8d196d0830e461caec0f8b5cc1a43de35727ce0a2'
  'ef50b80ae1d55a5f48c94db21cf74c3543723af4e89f85eb9d80c0900b1efdf1'
  'd44c2e236aee3b2fe75d5814ef0891e6e9016c9c328d8b2a8582d0db7073ca61'
  'c79f379706ec1cd3691a0f34c26bb0cca715b7e096e68b092b846fb64c52fa92'
  'b3df9951aa662eafdf9f40993943ccd11b72b66d2208812283234f8b3d3c7114'
  'cc700229374934d6326d2550b7049792048b080816942b7a11144fd8fbe222b7'
  '03f6d0e9cd9ce31692cfe1aab30cd28c10f9b228a9a53a6334b33b9e0dc40edb'
  'f138b87f8ed374ab8e3ae56a0543f5df907a8fe64494edddd26a7e319591e4a0'
  'e255d287a489f42966222a86fdae76ff60445a8c76488062b5975efaa0dcb22b'
  '3a0c667c98f53d596e757bfb256df2e9d8fee01cab356e6ff56b3e7bb8327dea'
  '27f4e9eb96d55c741dd09403d525565250577d648f88d50a0401ac545250b224'
  '57defebeadc0051ab0778e558f80b44b0bff91b64b8645445d222a0d830d5eaf'
  'df7f902a47932e2a4aa2fb21b5312dc3aae773687b46fe1a2125e41556e9fb3f'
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
  # app-64.7z 用 LZMA2+BCJ2 压缩，7-Zip 26.06 多线程解该归档会在 app.asar 等
  # 大文件上 CRC 失败（Data Error），解出的 asar 被截断且退出码非 0。单线程
  # 解压正常；这里同时检查退出码，避免把截断的载荷打进包里。
  7z x -y -o"$srcdir/nsis" "minimax-code-${pkgver}.exe" >/dev/null || return 1
  7z x -y -mmt=1 -o"$srcdir/payload" "$srcdir/nsis/\$PLUGINSDIR/app-64.7z" >/dev/null || return 1
  node "$srcdir/patch-region.js" "$srcdir/payload/resources/app.asar" intl
}

build() {
  cd "$srcdir"
  rm -rf "$srcdir/stage"
  install -dm755 "$srcdir/stage"
  unzip -q "$srcdir/electron-v${_electron}-linux-x64.zip" -d "$srcdir/stage"
  mv "$srcdir/stage/electron" "$srcdir/stage/minimax-code"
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
  cp -a "$srcdir/stage" "$pkgdir/opt/minimax-code-intl"

  install -Dm755 "$srcdir/minimax-code-intl.sh" "$pkgdir/usr/bin/minimax-code"
  install -Dm644 "$srcdir/minimax-code-intl.desktop" \
    "$pkgdir/usr/share/applications/minimax-code-intl.desktop"

  local size
  for size in 16 22 24 32 48 64 128 256 512; do
    install -Dm644 "$srcdir/minimax-code-intl-${size}.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/minimax-code-intl.png"
  done

  install -Dm644 "$srcdir/stage/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron"
  install -Dm644 "$srcdir/stage/LICENSES.chromium.html" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
