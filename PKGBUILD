pkgname=ugreen-ctl
pkgver=0.1.1
pkgrel=1
pkgdesc="Control UGREEN Bluetooth headphones from Linux (noise control, equalizer, battery)"
arch=('any')
url="https://github.com/delta-whiplash/ugreen-ctl"
license=('GPL-3.0-only')
depends=('python-dbus' 'python-gobject')
source=("$pkgname-$pkgver.tar.gz::https://github.com/delta-whiplash/ugreen-ctl/archive/v$pkgver.tar.gz")
sha256sums=('6dc71a2f76ea77664c1aec513a398f1bebe9b8caa1ab6b9fbf5eee0c9f4d4642')

package() {
    cd "$srcdir/ugreen-ctl-$pkgver"
    install -Dm755 ugreen-ctl "$pkgdir/usr/bin/ugreen-ctl"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 docs/PROTOCOL.md "$pkgdir/usr/share/doc/$pkgname/PROTOCOL.md"
    install -Dm644 caelestia/UgreenCard.qml "$pkgdir/usr/share/$pkgname/caelestia/UgreenCard.qml"
    install -Dm755 caelestia/apply-card.py "$pkgdir/usr/bin/caelestia-ugreen-card"
    install -Dm644 packaging/ugreen-ctl-card.hook "$pkgdir/usr/share/libalpm/hooks/ugreen-ctl-card.hook"
}
