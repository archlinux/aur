# Maintainer: Atharva Potdar <atharva-potdar@users.noreply.github.com>
pkgname=fraypad-bin
pkgver=0.6.5
pkgrel=1
pkgdesc="High-performance virtual control software for Linux"
arch=('x86_64')
url="https://github.com/fraypad-hq/fraypad"
license=('Apache-2.0')
depends=('dbus')
provides=('fraypad')
conflicts=('fraypad')
source=(
    "fraypad-${pkgver}.tar.gz::https://github.com/fraypad-hq/fraypad/releases/download/v0.6.5/fraypad-linux-x86_64.tar.gz"
    "fraypad-tray-${pkgver}.tar.gz::https://github.com/fraypad-hq/fraypad/releases/download/v0.6.5/fraypad-tray-linux-x86_64.tar.gz"
)
sha256sums=(
    'fcc758c149b247b3fb373bbdd74c15fef7b66ffa89e78d4b1a2bd41bf12d7b25'
    'b00e6d063f9b2e7b9b305c6b76a6a56e072a10e5a079bca45abd3c039b7fa0a6'
)

package() {
    install -Dm755 "$srcdir/fraypad-linux-x86_64" "$pkgdir/usr/bin/fraypad"
    install -Dm755 "$srcdir/fraypad-tray" "$pkgdir/usr/bin/fraypad-tray"
    install -Dm644 "$srcdir/fraypad-tray.desktop" "$pkgdir/usr/share/applications/fraypad-tray.desktop"
    install -Dm644 "$srcdir/fraypad.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/fraypad.svg"
}
