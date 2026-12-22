# Maintainer: syrupderg <syrupderg at proton dot me>

pkgname=asus-linux-airplane-indicator
pkgver=1.1.0
pkgrel=1
pkgdesc="Control the airplane mode light on the ASUS TUF Gaming A16 (FA617NSR), or use it for Num Lock and more"
arch=('x86_64')
url="https://github.com/syrupderg/asus-linux-airplane-indicator"
license=('GPL-3.0-or-later')
depends=('glibc')
conflicts=('asus-airplane-led')  # former name
backup=('etc/airplane-led.conf')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1b1591a1f707be4b1be90908ba56828571a50ef4d59db48eb7d43283aa9fda09')

build() {
	cd "$pkgname-$pkgver"
	make
}

package() {
	cd "$pkgname-$pkgver"
	make DESTDIR="$pkgdir" PREFIX=/usr UNITDIR=/usr/lib/systemd/system install-systemd
}
