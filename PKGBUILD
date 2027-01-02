# Maintainer: George Tsiamasiotis <george@tsiamasiotis.gr>

pkgbase=ghdl
pkgname=(ghdl libghdl)
pkgver=6.1.0
pkgrel=2
arch=('x86_64')
url='https://github.com/ghdl/ghdl'
license=('GPL-2.0-or-later')

makedepends=(
	'gcc-ada')

source=(
	"$pkgbase-$pkgver.tar.gz::https://github.com/ghdl/ghdl/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('23af8b19f0e6e6a88229abd3714f4444ba89b18de46610833870dc0a6dcddce9')

build() {
	cd "$pkgbase-$pkgver"

	export ADA_FLAGS='-O2'
	./configure --prefix=/usr

	# make -j has no effect, since most of the time is spent in a single gnatmake invocation.
	# gnatmake -R removes the RUNPATH, which is fine since arch uses /usr/lib for the ada runtime.
	make GNATMAKE="gnatmake -j$(nproc) -R"
}

check() {
	cd "$pkgbase-$pkgver"

	# PYTHON=true is a hack to skip python tests, since we don't package pyGHDL here.
	make test PYTHON=true
}

package_ghdl() {
	pkgdesc='VHDL 2008/93/87 simulator - mcode backend'
	depends=(
		'bash'
		'glibc'
		'libgcc'
		'zlib')
	optdepends=(
		'libghdl: shared library for external tools'
		'python-pyghdl: python bindings and utilities')

	cd "$pkgbase-$pkgver"

	make DESTDIR="$pkgdir" install

	# Remove libghdl.a
	rm "$pkgdir"/usr/lib/libghdl.{a,link}

	# The shared library is in its own package
	rm "$pkgdir"/usr/lib/libghdl-*.so
	rm "$pkgdir"/usr/include/ghdl/synth{,_gates}.h

	# Install man page
	install -Dm0644 -t "$pkgdir/usr/share/man/man1" doc/ghdl.1

	# Remove windows versions of the vendor scripts
	rm "$pkgdir"/usr/lib/ghdl/vendors/*.{ps1,psm1}
}

package_libghdl() {
	pkgdesc='GHDL shared library'
	depends=(
		'gcc-ada'      # libgnat
		"ghdl=$pkgver" # VHDL standard libraries
		'glibc'
		'libgcc')

	cd "$pkgbase-$pkgver"

	install -Dm755 -t "$pkgdir/usr/lib" lib/libghdl-*.so
	install -Dm644 -t "$pkgdir/usr/include/ghdl" src/synth/include/synth{,_gates}.h
}

