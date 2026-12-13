# Maintainer: Kirill Zhumarin <kirill.zhumarin@gmail.com>
pkgname=btvirt
pkgver=5.88
pkgrel=2
pkgdesc='Bluetooth controller emulator'
arch=(x86_64)
url='https://www.bluez.org/'
license=(GPL-2.0-or-later LGPL-2.1-or-later BSD-2-Clause)
depends=(glibc)
makedepends=(dbus glib2 python-docutils)
source=("https://www.kernel.org/pub/linux/bluetooth/bluez-$pkgver.tar.xz"
        LICENSE.ecc)
sha256sums=('6952c39eb5f8b0ee712cc50ab3bcff03be17c410dd97ca640f4849d9a1653ba3'
            '597ef3a5d00a297289ddec9b103175a08769abde754f4f0ca1d262734ed60751')

build() {
	cd "bluez-$pkgver"
	./configure --prefix=/usr \
		--enable-testing \
		--disable-client \
		--disable-obex \
		--disable-systemd \
		--disable-udev
	make emulator/btvirt doc/btvirt.1
}

check() {
	cd "bluez-$pkgver"
	[[ $(emulator/btvirt --version) == "$pkgver" ]]
}

package() {
	cd "bluez-$pkgver"
	install -Dm755 emulator/btvirt "$pkgdir/usr/bin/btvirt"
	install -Dm644 doc/btvirt.1 "$pkgdir/usr/share/man/man1/btvirt.1"
	install -Dm644 "$srcdir/LICENSE.ecc" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ecc"
}
