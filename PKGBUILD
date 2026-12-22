# Maintainer: syrupderg <syrupderg at proton dot me>

pkgname=asus-linux-airplane-indicator
pkgver=1.0.0
pkgrel=1
pkgdesc="Control the airplane mode light on the ASUS TUF Gaming A16 (FA617NSR), or use it for Num Lock and more"
arch=('any')
url="https://github.com/syrupderg/asus-linux-airplane-indicator"
license=('GPL-3.0-or-later')
depends=('python>=3.13' 'systemd')
conflicts=('asus-airplane-led')  # former name
backup=('etc/airplane-led.conf')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ed6a6be416dddde34888888db795474824ad12d9f413d2d73283848653a9f800')

package() {
	cd "$pkgname-$pkgver"
	install -Dm755 airplane-led.py "$pkgdir/usr/lib/airplane-led/airplane-led.py"
	install -Dm644 airplane-led.service "$pkgdir/usr/lib/systemd/system/airplane-led.service"
	install -Dm644 airplane-led.conf "$pkgdir/etc/airplane-led.conf"
	sed -i 's#/usr/local/lib/#/usr/lib/#' "$pkgdir/usr/lib/systemd/system/airplane-led.service"
}
