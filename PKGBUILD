# Maintainer: Thien An Dang Thanh <thienandangthanh at gmail dot com>
pkgname=aicoworker-bin
pkgver=2026.8.31
pkgrel=2
pkgdesc='Graphical AI assistant powered by OpenClaw (official binary)'
arch=('x86_64')
url='https://github.com/Neurons-AI/aicoworker'
license=('LicenseRef-PolyForm-Perimeter-1.0.0' 'MIT' 'BSD-3-Clause')
depends=(
  'alsa-lib' 'at-spi2-core' 'bubblewrap' 'cairo' 'dbus' 'expat'
  'glib2' 'glibc' 'gtk3' 'libcups' 'libgcc' 'libgomp' 'libnotify'
  'libstdc++' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext'
  'libxfixes' 'libxkbcommon' 'libxrandr' 'libxss' 'libxtst' 'mesa'
  'nspr' 'nss' 'pango' 'socat' 'systemd-libs' 'util-linux-libs'
  'vulkan-icd-loader' 'xdg-utils'
)
optdepends=('libappindicator: tray integration on desktops using AppIndicator')
makedepends=('patchelf')
provides=("aicoworker=$pkgver")
conflicts=('aicoworker')
# Preserve upstream prebuilt runtimes, native modules, and their debug data.
options=('!strip' '!debug')
source=("https://github.com/Neurons-AI/aicoworker/releases/download/v${pkgver}/AICoworker-${pkgver}-linux-amd64.deb")
noextract=("AICoworker-${pkgver}-linux-amd64.deb")
sha256sums=('c9a5f919bee4c2f3caeaf8929ef2a91b61638f2305cb51a1e85a15c9c610b522')

prepare() {
  bsdtar -xf "AICoworker-${pkgver}-linux-amd64.deb" data.tar.xz
}

package() {
  bsdtar -xf "$srcdir/data.tar.xz" -C "$pkgdir"

  # Keep sibling-library lookup without searching the current working directory.
  local runtime library
  for runtime in \
    "$pkgdir/opt/AICoworker/resources/app.asar.unpacked/node_modules/node-llama-cpp/llama/localBuilds" \
    "$pkgdir/opt/AICoworker/resources/openclaw/node_modules/node-llama-cpp/llama/localBuilds"; do
    for library in "$runtime"/linux-x64*/Release/*.so; do
      if [[ $(patchelf --print-rpath "$library") == "\$ORIGIN:" ]]; then
        patchelf --set-rpath "\$ORIGIN" "$library"
      fi
    done
  done

  # Upstream can replace the application code with bundles downloaded at run time.
  # Start it through a wrapper that keeps it on the packaged code.
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/aicoworker" <<'EOF'
#!/bin/sh
export AICOWORKER_NO_CODE_PACK=1
exec /opt/AICoworker/aicoworker "$@"
EOF

  # Upstream writes an unescaped multiline Comment. Whatever its wording, keep only
  # blank lines, comments, group headers and key=value lines.
  sed -i -E \
    -e '/^($|#|\[|[A-Za-z0-9-]+(\[[^]]+\])?=)/!d' \
    -e '/^Comment=/c\Comment=AI Assistant powered by OpenClaw' \
    -e 's|^Exec=/opt/AICoworker/aicoworker|Exec=/usr/bin/aicoworker|' \
    "$pkgdir/usr/share/applications/aicoworker.desktop"

  # Chromium's setuid sandbox fallback requires a root-owned mode-4755 helper.
  chmod 4755 "$pkgdir/opt/AICoworker/chrome-sandbox"

  install -Dm644 "$pkgdir/opt/AICoworker/resources/app-source/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -m644 "$pkgdir/opt/AICoworker/LICENSE.electron.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  install -m644 "$pkgdir/opt/AICoworker/LICENSES.chromium.html" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
