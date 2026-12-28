# Maintainer: Seppia <archlinux@seppia.net>

pkgname=slibc-git
pkgver=r12.96c5760
pkgrel=1
pkgdesc="Simple C library with useful routines, handy to have ready for use in personal projects"
arch=('i686' 'x86_64' 'aarch64' 'arm')
url="https://git.seppia.net/seppia/slibc.git"
license=('GPLv3')
groups=()
depends=()
makedepends=('git')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
replaces=()
backup=()
options=()
install=
source=('git+https://git.seppia.net/seppia/slibc.git')
noextract=()
sha512sums=('SKIP')

pkgver() {
	cd "${srcdir}/${pkgname%-git}"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
	cd "${srcdir}/${pkgname%-git}"
	make
}

package() {
	cd "${srcdir}/${pkgname%-git}"
	make DESTDIR="$pkgdir/" install
}
