# Maintainer: TheAssFoundation <356856693+TheAssFoundation@users.noreply.github.com>
pkgname=ass-reconnect
pkgver=0.1.1
pkgrel=1
pkgdesc='Restore previously connected trusted Bluetooth devices on graphical login'
arch=('any')
license=('MIT')
depends=('bluez' 'python-gobject' 'systemd')
checkdepends=('dbus')
url='https://github.com/TheAssFoundation/ass-reconnect'
source=("$pkgname-$pkgver.tar.gz::https://codeload.github.com/TheAssFoundation/$pkgname/tar.gz/refs/tags/v$pkgver")
sha256sums=('fafc2ab6785023eeae326be9204f39b2124a5ea78753676a7253a343c445833b')

check() {
    cd "$pkgname-$pkgver"
    python -B -m unittest -v test_reconnect
    dbus-run-session -- python -B test_bus.py
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm644 reconnect.py "$pkgdir/usr/lib/$pkgname/reconnect.py"
    install -Dm644 ass-reconnect.service "$pkgdir/usr/lib/systemd/user/ass-reconnect.service"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
