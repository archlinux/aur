# Maintainer: M1829 <m1829js@gmail.com>
pkgname=mxset
pkgver=2.2.1
pkgrel=0
pkgdesc='An C utility library for C99+'
arch=('x86_64' 'i686' 'aarch64')
url='https://codeberg.org/Muhamix/mxset'
license=('LGPL-3.0-or-later')
source=("$pkgname-$pkgver::https://codeberg.org/Muhamix/mxset/archive/v$pkgver.tar.gz")
sha256sums=('1d1b65500b823553cda8b61b735ff437eaf56ca6ed4da190a51227d09d85d373')
options=('staticlibs')
conflicts=('mxset-cpp')

package() {
	cd "$srcdir/$pkgname"
	mkdir -p "$pkgdir/usr/lib"
	mkdir -p "$pkgdir/usr/include"
	make install PREFIX="$pkgdir/usr" CC=cc
}
