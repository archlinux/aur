# Maintainer: George Tsiamasiotis <george@tsiamasiotis.gr>

pkgname=ghdl
pkgver=6.1.0
pkgrel=1
arch=('x86_64')
pkgdesc='VHDL 2008/93/87 simulator - mcode backend'
url='https://github.com/ghdl/ghdl'
license=('GPL-2.0-or-later')

depends=(
	'gcc-ada')
optdepends=(
	'python-pyghdl: python bindings and utilities')

source=( # Upstream likes moving this tag - I'm really tempted to just pin a commit.
	"$pkgname-$pkgver.tar.gz::https://github.com/ghdl/ghdl/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('23af8b19f0e6e6a88229abd3714f4444ba89b18de46610833870dc0a6dcddce9')

build() {
	cd "$pkgname-$pkgver"

	./configure --prefix=/usr

	# make -j has no effect, since most of the time is spent in a single gnatmake invocation.
	# gnatmake -R removes the RUNPATH, which is fine since arch uses /usr/lib for the ada runtime.
	make GNATMAKE="gnatmake -j$(nproc) -R"
}

check() {
	cd "$pkgname-$pkgver"

	# PYTHON=true is a hack to skip python tests, since we don't package pyGHDL here.
	make test PYTHON=true
}

package() {
	cd "$pkgname-$pkgver"

	make DESTDIR="$pkgdir" install

	# Static libraries don't need to be executable
	chmod 644 "$pkgdir/usr/lib/libghdl.a"

	# Install man page
	install -Dm0644 -t "$pkgdir/usr/share/man/man1" doc/ghdl.1

	# Windows versions of the vendor scripts
	rm "$pkgdir"/usr/lib/ghdl/vendors/*.{ps1,psm1}
}
