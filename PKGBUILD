# Maintainer: pvtoari <arielroque@protonmail.com>

pkgname=mistral-vibe-desktop-bin
pkgver=1.12.0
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
  'xdotool: window automation features'
)
source=("https://storage.googleapis.com/mistralai-ci-desktop-app/vibe-${pkgver}-amd64-linux.deb")
sha256sums=('46177d597a8cf7cddc6f0a5adbcdc24b214d4bfce06ce5d524934633c2abdbc0')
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
