# Maintainer: Seppia <archlinux@seppia.net>

pkgname=slibc
pkgver=0.1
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
sha512sums=('0e7dc101b2c44b92270aab61f1dd305cab6a4089fcf4d7a3c1814d888a33b70bb3cca2262155dc029c6745cd8e22554fd2097858648ff0189f89788561982ca9')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	make
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	make DESTDIR="${pkgdir}/" install
}
