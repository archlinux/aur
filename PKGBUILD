# Maintainer: George Tsiamasiotis <george@tsiamasiotis.gr>

pkgname=ghdl-llvm
pkgver=6.1.0
pkgrel=1
arch=('x86_64')
pkgdesc='VHDL 2008/93/87 simulator - LLVM backend'
url='https://github.com/ghdl/ghdl'
license=('GPL-2.0-or-later')

depends=(
	'gcc'          # Links the simulation executables
	"ghdl=$pkgver"
	'glibc'
	'libgcc'
	'libstdc++'
	'llvm-libs'
	'zlib')        # Linked into the simulation executables
makedepends=(
	'gcc-ada'
	'llvm')

# lto (-flto=auto) breaks libgrt.a when linking accross gcc/clang.
options=(!lto)

source=(
	"ghdl-$pkgver.tar.gz::https://github.com/ghdl/ghdl/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('23af8b19f0e6e6a88229abd3714f4444ba89b18de46610833870dc0a6dcddce9')

build() {
	cd "ghdl-$pkgver"

	export ADA_FLAGS='-O2'
	export CXX=g++ # Defaults to clang++
	./configure \
		--prefix=/usr \
		--libghdldir=lib/ghdl-llvm \
		--with-llvm-config \
		--disable-libghdl

	# make -j has no effect, since most of the time is spent in a few gnatmake invocations.
	make GNATMAKE="gnatmake -j$(nproc)"
}

check() {
	cd "ghdl-$pkgver"

	# The LLVM backend can only be tested once installed. It finds its install prefix by
	# looking for lib/ghdl, which normally comes from the ghdl package.
	make DESTDIR="$srcdir/install" install
	mkdir -p "$srcdir/install/usr/lib/ghdl"

	# PYTHON=true is a hack to skip python tests, since we don't package pyGHDL here.
	GHDL="$srcdir/install/usr/bin/ghdl" PYTHON=true ./testsuite/testsuite.sh
}

package() {
	cd "ghdl-$pkgver"

	make DESTDIR="$pkgdir" install

	# Allow installing alongside the mcode backend
	mv "$pkgdir"/usr/bin/ghdl{,-llvm}

	# Already in the ghdl package
	rm "$pkgdir"/usr/bin/ghwdump
	rm "$pkgdir"/usr/lib/lib{ghw,ghdlvpi}.so
	rm -r "$pkgdir"/usr/include
	rm -r "$pkgdir"/usr/lib/ghdl-llvm/{vendors,bash_toolbox.sh}
}

