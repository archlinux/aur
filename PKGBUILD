# Maintainer: pvtoari <arielroque@protonmail.com>

pkgname=mistral-vibe-desktop-bin
pkgver=1.9.0
pkgrel=1
pkgdesc='Desktop client for Mistral Vibe'
arch=('x86_64')
url='https://mistral.ai/products/vibe/'
license=('LicenseRef-Proprietary')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'gtk3'
  'libdrm'
  'libnotify'
  'libsecret'
  'libxkbfile'
  'libxss'
  'libxtst'
  'mesa'
  'nss'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=(
  'libappindicator-gtk3: system tray icon'
  'xdotool: window automation features'
)
source=("vibe-${pkgver}-amd64-linux.deb::https://chat.mistral.ai/download/vibe-desktop/linux-deb?from=website")
sha256sums=('bd12be14b4cc40c6252defda3f93ef409ac9574ee5fb399af1128c5c9e2ac0f6')
options=(!strip)

prepare() {
  bsdtar -xf "$srcdir/vibe-${pkgver}-amd64-linux.deb"
}

package() {
  bsdtar -xf "$srcdir/data.tar."* -C "$pkgdir"

  chmod 4755 "$pkgdir/opt/Vibe/chrome-sandbox"

  install -dm755 "$pkgdir/usr/bin"
  ln -s /opt/Vibe/le-chat-desktop "$pkgdir/usr/bin/le-chat-desktop"

  install -Dm644 "$pkgdir/opt/Vibe/LICENSE.electron.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.electron.txt"
  install -Dm644 "$pkgdir/opt/Vibe/LICENSES.chromium.html" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSES.chromium.html"
}
