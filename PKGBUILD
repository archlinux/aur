# Maintainer: M1829 <m1829js@gmail.com>
pkgname=mxset
pkgver=2.2.0
pkgrel=1
pkgdesc='An C utility library for C99+'
arch=('x86_64' 'i686' 'aarch64')
url='https://codeberg.org/Muhamix/mxset'
license=('LGPL-3.0-or-later')
source=("$pkgname-$pkgver::https://codeberg.org/Muhamix/mxset/archive/v$pkgver.tar.gz")
sha256sums=('55d2ad6b81e5bf7413db525e4dc35679715db65c886a16305f92f1efd2dc224a')
options=('staticlibs')
conflicts=('mxset-cpp')

package() {
	cd "$srcdir/$pkgname"
	mkdir -p "$pkgdir/usr/lib"
	mkdir -p "$pkgdir/usr/include"
	make install PREFIX="$pkgdir/usr" CC=cc
}
