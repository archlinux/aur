# Maintainer: Grant Moyer <dev@grantmoyer.com>
pkgname=xtensa-esp-elf-gdb-bin
pkgver=18.1_20261216
pkgrel=1
pkgdesc='Espressif fork of GDB with support for Xtensa architechture ESP32 family chips'
arch=('x86_64')
url='https://github.com/espressif/binutils-gdb'
license=('GPL-3.0-or-later')
optdepends=("gdb-common=${pkgver%_*}: gdb python components for quality of life features")
provides=('xtensa-esp-elf-gdb')
conflicts=('xtensa-esp-elf-gdb')
source=("https://github.com/espressif/binutils-gdb/releases/download/esp-gdb-v${pkgver}/xtensa-esp-elf-gdb-${pkgver}-x86_64-linux-gnu.tar.gz")
sha256sums=('3dd9408ed7c14ae673786b98c5918df06c419e7a11b0a9c5932c3e3ed6a1732f')

package() {
	# only package files not provided by native GDB
	install -m755 -d "$pkgdir/usr/share"
	cp -r \
		"xtensa-esp-elf-gdb/bin" \
		"xtensa-esp-elf-gdb/lib" \
		"$pkgdir/usr"
	cp -r \
		"xtensa-esp-elf-gdb/share/man" \
		"$pkgdir/usr/share"
}
