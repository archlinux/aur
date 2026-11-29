# Maintainer: Atharva Potdar <atharva-potdar@users.noreply.github.com>
pkgname=fraypad-bin
pkgver=0.6.4
pkgrel=1
pkgdesc="High-performance virtual control software for Linux"
arch=('x86_64')
url="https://github.com/fraypad-hq/fraypad"
license=('Apache-2.0')
depends=('dbus')
provides=('fraypad')
conflicts=('fraypad')
source=(
    "fraypad-${pkgver}.tar.gz::https://github.com/fraypad-hq/fraypad/releases/download/v0.6.4/fraypad-linux-x86_64.tar.gz"
    "fraypad-tray-${pkgver}.tar.gz::https://github.com/fraypad-hq/fraypad/releases/download/v0.6.4/fraypad-tray-linux-x86_64.tar.gz"
)
sha256sums=(
    '14b6a030ed59aaadac88a8929d5b14ad730b38cb3b4969b65c31146e070ba238'
    '8171b1cac73fae42e095248c5500ff4614ea501f88c307ecf2d5e1ea1a6e1f71'
)

package() {
    install -Dm755 "$srcdir/fraypad-linux-x86_64" "$pkgdir/usr/bin/fraypad"
    install -Dm755 "$srcdir/fraypad-tray" "$pkgdir/usr/bin/fraypad-tray"
    install -Dm644 "$srcdir/fraypad-tray.desktop" "$pkgdir/usr/share/applications/fraypad-tray.desktop"
    install -Dm644 "$srcdir/fraypad.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/fraypad.svg"
}
