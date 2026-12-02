# Maintainer: Adrián Arroyo Calle <adrian.arroyocalle@gmail.com>

pkgname=trealla
pkgver=3.15.62
pkgrel=1
pkgdesc="A compact, efficient Prolog interpreter with ISO compliant aspirations."
arch=('i686' 'x86_64')
url="https://github.com/trealla-prolog/trealla"
license=('MIT')
depends=('glibc' 'readline' 'vim' 'openssl')
makedepends=('gcc' 'make')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/trealla-prolog/trealla/archive/v${pkgver}.tar.gz")
sha256sums=('303e6d6bf7dbbe192ea05a051690248a8702cd7d1e969f27a6aad39bbc9c7341')

build() {
    cd $srcdir/trealla-prolog-$pkgver

    make
}

package() {
    mkdir -p $pkgdir/usr/bin
    cp $srcdir/trealla-prolog-$pkgver/tpl $pkgdir/usr/bin/
}
