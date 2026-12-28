# Maintainer: Seppia <archlinux@seppia.net>

pkgname=slibc
pkgver=0.1.5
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
sha512sums=('d74b30b29442f782b5665700492f1e00f83a49b29f09a252929c3451639162ca5a0decd97964737a2a46186fb90615dbff088c27d70645a4f998e96b801d55bf')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	make
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	make DESTDIR="${pkgdir}/" install
}
