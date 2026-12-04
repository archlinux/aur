# Maintainer: aksr <aksr88 at gmail dot com>
pkgname=icnc-git
pkgver=0.01.r1.0cc32d6
pkgrel=1
pkgdesc='A backend compiler for the Icon Programming Language'
arch=('i686' 'x86_64')
url='https://github.com/CheyenneWills/icnc'
license=('0BSD')
depends=('icon' 'libx11')
makedepends=('git' 'clang')
provides=("${pkgname%-*}")
conflicts=("${pkgname%-*}")
source=("$pkgname::git+$url")
sha256sums=('SKIP')

pkgver() {
	cd "$srcdir/${pkgname}"
	printf "%s.r%s.%s" "$(git describe --long | sed 's/^v//;s/-.*//g')" \
	                   "$(git rev-list --count HEAD)" \
	                   "$(git rev-parse --short HEAD)"
}

build() {
	cd "$srcdir/${pkgname}"
	make
}

#check() {
#	cd "$srcdir/${pkgname}"
#	make -k check
#}

package() {
	cd "$srcdir/${pkgname}"
	make DESTDIR="$pkgdir/" PREFIX="/usr" install
}
