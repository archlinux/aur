# Maintainer: Seppia <archlinux@seppia.net>

pkgname=slibc
pkgver=0.1.1
pkgrel=1
pkgdesc="Simple C library with useful routines, handy to have ready for use in personal projects"
arch=('i686' 'x86_64' 'aarch64' 'arm')
url="https://git.seppia.net/seppia/slibc.git"
license=('GPLv3')
groups=()
depends=()
provides=("${pkgname}")
conflicts=("${pkgname}-git")
replaces=()
backup=()
options=()
install=
source=("https://git.seppia.net/seppia/slibc.git/snapshot/${pkgname}-${pkgver}.tar.gz")
sha512sums=('ad5d142022aee1af247fb7fec1436941a5a38f5fb39f5d3c6b3fc53bd24ddeb4174da87804c41b675609a8dbab954b2af6422c62bd190fe4b48efa7cf8f685de')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	make
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	make DESTDIR="${pkgdir}/" install
}
