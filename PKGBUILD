# Maintainer: Kirill Zhumarin <kirill.zhumarin@gmail.com>
pkgname=btvirt-git
pkgver=5.88.r191.ga083e526e
pkgrel=2
pkgdesc='Bluetooth controller emulator (Git)'
arch=(x86_64)
url='https://www.bluez.org/'
license=(GPL-2.0-or-later LGPL-2.1-or-later BSD-2-Clause)
depends=(glibc)
makedepends=(dbus git glib2 python-docutils)
provides=("btvirt=$pkgver")
conflicts=(btvirt)
source=('git+https://git.kernel.org/pub/scm/bluetooth/bluez.git'
        LICENSE.ecc)
sha256sums=('SKIP'
            '597ef3a5d00a297289ddec9b103175a08769abde754f4f0ca1d262734ed60751')

pkgver() {
	cd bluez
	git describe --long --tags --match '[0-9]*.[0-9]*' | sed 's/-\([0-9]\+\)-g/.r\1.g/;s/-/./g'
}

prepare() {
	cd bluez
	./bootstrap
}

build() {
	cd bluez
	./configure --prefix=/usr \
		--enable-testing \
		--disable-client \
		--disable-obex \
		--disable-systemd \
		--disable-udev
	make emulator/btvirt doc/btvirt.1
}

check() {
	cd bluez
	emulator/btvirt --help >/dev/null
}

package() {
	cd bluez
	install -Dm755 emulator/btvirt "$pkgdir/usr/bin/btvirt"
	install -Dm644 doc/btvirt.1 "$pkgdir/usr/share/man/man1/btvirt.1"
	install -Dm644 "$srcdir/LICENSE.ecc" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.ecc"
}
