pkgname=ugreen-ctl
pkgver=0.1.0
pkgrel=1
pkgdesc="Control UGREEN Bluetooth headphones from Linux (noise control, equalizer, battery)"
arch=('any')
url="https://github.com/delta-whiplash/ugreen-ctl"
license=('GPL-3.0-only')
depends=('python-dbus' 'python-gobject')
source=("$pkgname-$pkgver.tar.gz::https://github.com/delta-whiplash/ugreen-ctl/archive/v$pkgver.tar.gz")
sha256sums=('22991566a9161aede9de29b5218b41d42ed789bc9ae64e96ad0615ee833c1f45')

package() {
    cd "$srcdir/ugreen-ctl-$pkgver"
    install -Dm755 ugreen-ctl "$pkgdir/usr/bin/ugreen-ctl"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 docs/PROTOCOL.md "$pkgdir/usr/share/doc/$pkgname/PROTOCOL.md"
}
