# Maintainer: Dr-Dd <idone.leonardo@gmail.com>
_pkgname=usbpoll
pkgname=usbpoll-dkms
pkgver=0.1.0
pkgrel=2
pkgdesc="Override the polling rate of low/full-speed USB devices on xHCI (DKMS)"
arch=('any')
url="https://github.com/Dr-Dd/usbpoll"
license=('GPL-2.0-only')
depends=('dkms')
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bd7273b2f1eef7d00f88284e8ed8f1fedb6a229bca4957ee66c78db468d6f8e0')

package() {
	cd "$_pkgname-$pkgver"
	local src="$pkgdir/usr/src/$_pkgname-$pkgver"
	install -Dm644 usbpoll.c Makefile -t "$src"
	sed "s/@PKGVER@/$pkgver/" dkms.conf > "$src/dkms.conf"
	chmod 644 "$src/dkms.conf"
	install -Dm644 usbpoll-load.conf "$pkgdir/usr/lib/modules-load.d/usbpoll.conf"
	install -Dm644 usbpoll.conf.example README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
