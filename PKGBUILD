# Maintainer: Thomas Weißschuh <aur t-8ch de>

pkgname=librtpi
pkgver=1.0.1
pkgrel=1
pkgdesc="Real-Time Priority Inheritance Library"
arch=('x86_64')
url="https://gitlab.com/linux-rt/librtpi"
license=(LGPL-2.1-only)
depends=()
source=("https://gitlab.com/linux-rt/librtpi/-/archive/${pkgver}/librtpi-${pkgver}.tar.gz")
sha256sums=('3fbd3b8de62474580a46fc9b623b204009248fbda30dc26b4a424bb61a5e7504')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	autoreconf -i

	./configure --prefix=/usr --sbindir=/usr/bin
	make
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	make DESTDIR="$pkgdir" install
}

check() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	CI_SERVER_NAME=GitLab make check
}
