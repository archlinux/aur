# Maintainer: Adrián Arroyo Calle <adrian.arroyocalle@gmail.com>

pkgname=ciao-lang
pkgver=1.26.0
pkgrel=1
pkgdesc="Ciao is a general purpose, multi-paradigm programming language in the Prolog family"
arch=('i686' 'x86_64')
url="https://github.com/ciao-lang/ciao"
license=('LGPL-2.1')
depends=('rlwrap')
makedepends=('gcc' 'make' 'which' 'rlwrap')
source=(https://github.com/ciao-lang/ciao/archive/v${pkgver}.tar.gz)
sha256sums=('bfb3f2a4bea06bedc54fa266eade50e849fd1b7b92f298dc518a639a8cdb74f5')

build() {
    cd "$srcdir/ciao-$pkgver"

    ./ciao-boot.sh configure
    ./ciao-boot.sh build
}

package() {
    cd "$srcdir/ciao-$pkgver"
    ./ciao-boot.sh install --prefix="$pkgdir/usr"
}
