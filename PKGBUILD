# Maintainer: kleintux <reg-archlinux AT klein DOT tuxli DOT ch>
# Contributor: Grigory Kirillov <txgk@bk.ru>

pkgname=newsraft
pkgver=0.39
pkgrel=1
pkgdesc='Feed reader with text-based user interface'
url='https://codeberg.org/newsraft/newsraft'
arch=('x86_64')
license=('ISC' 'MIT')
depends=(
	'glibc'
	'sqlite'
	'curl'
	'expat'
	'gumbo-parser'
	'hicolor-icon-theme'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${pkgname}-${pkgver}.tar.gz")
sha256sums=('6ab5b44cb4cce4fd06b5ab4633a49e3d815a4102895a1f15b68d8e8895dcdf5b')

build() {
	cd newsraft
	make CFLAGS="$CFLAGS $CPPFLAGS" LDFLAGS="$LDFLAGS"
}

check() {
	cd newsraft
	make CFLAGS="$CFLAGS $CPPFLAGS -fPIC" check
}

package() {
	cd newsraft
	make DESTDIR="${pkgdir}" PREFIX=/usr \
		EXAMPLES_DIR=/usr/share/doc/newsraft/example install
	install -Dm644 doc/changes.md README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
	install -Dm644 doc/license.txt doc/license-termbox2.txt \
		-t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
