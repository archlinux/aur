# Maintainer: Jacko Dirks <jacko dot dirks at gmail dot com>

pkgname=ghdl-llvm-standalone
pkgver=6.1.0
pkgrel=1
arch=('x86_64')
pkgdesc='VHDL 2019/2008/93/87 simulator - LLVM backend, no mcode dependencies'
url='https://github.com/ghdl/ghdl'
license=('GPL-2.0-or-later')

provides=(ghdl)
conflicts=(ghdl)

makedepends=(gcc-ada llvm clang)
options=(!lto)

source=("$pkgname-$pkgver.tar.gz::https://github.com/ghdl/ghdl/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('23af8b19f0e6e6a88229abd3714f4444ba89b18de46610833870dc0a6dcddce9')

build() {
    export ADA_FLAGS="-O3"
	cd "ghdl-$pkgver"
	./configure --prefix=/usr/ --with-llvm-config --disable-libghdl

    make GNATMAKE="gnatmake -j$(nproc)"
}

package() {
	cd "ghdl-$pkgver"

	make DESTDIR="$pkgdir" install

	# Install man page
	install -Dm0644 -t "$pkgdir/usr/share/man/man1" doc/ghdl.1
	# Remove windows versions of the vendor scripts
	rm "$pkgdir"/usr/lib/ghdl/vendors/*.{ps1,psm1}
}
