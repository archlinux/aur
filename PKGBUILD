# Maintainer: pshycodr <https://github.com/pshycodr/airctl>
pkgname=airctl-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Modern WiFi and DNS management tool for Linux (prebuilt binary)"
arch=('x86_64')
url="https://github.com/pshycodr/airctl"
license=('GPL-3.0-only')

depends=('gtk4' 'gtk4-layer-shell' 'networkmanager')
optdepends=(
  'polkit: elevated systemd-resolved DNS setup'
  'xdg-utils: open GitHub links'
)

provides=('airctl')
conflicts=('airctl')

options=('!strip' '!debug')

source=(
  "airctl-${pkgver}::https://github.com/pshycodr/airctl/releases/download/v${pkgver}/airctl.bin"
  "airctl-${pkgver}.desktop::https://github.com/pshycodr/airctl/releases/download/v${pkgver}/airctl.desktop"
  "airctl-${pkgver}.png::https://github.com/pshycodr/airctl/releases/download/v${pkgver}/airctl.png"
)

# CI stamps pkgver, pkgrel, and real checksums via updpkgsums at release time.
sha256sums=('faece8f5859084aa723650e89eaa6599317142c6d261b590c362623b4c87d84b'
            '180490b09e63e435f376080e104ef44751cca4b4ca253e5635d70e26fc1a0788'
            '52a7739d4c5df047278af3d363ce6b0c6463d2afa151eeb0efda392b683dcb29')

package() {
  install -Dm755 "$srcdir/airctl-${pkgver}" \
    "$pkgdir/usr/bin/airctl"

  install -Dm644 "$srcdir/airctl-${pkgver}.desktop" \
    "$pkgdir/usr/share/applications/airctl.desktop"

  install -Dm644 "$srcdir/airctl-${pkgver}.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/airctl.png"
}
