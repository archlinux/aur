# Maintainer: Adrián Arroyo Calle <adrian.arroyocalle@gmail.com>

pkgname=fleng
pkgver=23
pkgrel=1
pkgdesc="A low level concurrent logic programming language descended from Prolog"
arch=('x86_64')
url="http://www.call-with-current-continuation.org/fleng/fleng.html"
license=("Public Domain")
depends=('sdl2' 'sdl2_image' 'sdl2_mixer' 'sdl2_ttf')
makedepends=('gcc' 'make')
options=('!strip' '!lto' '!debug')
source=(http://www.call-with-current-continuation.org/fleng/fleng-${pkgver}.tgz)
sha256sums=('23c92ccb75006a1fcb4efb4daf38e1c39bcd50ce796daf348afa384bfaf9c878')
internal="587d6de9"

build() {
    cd $srcdir/fleng-$pkgver-$internal
    ./configure --prefix="$pkgdir/usr"
    make
}

check() {
    cd $srcdir/fleng-$pkgver-$internal
    make check
}

package() {
    cd $srcdir/fleng-$pkgver-$internal
    make install
}
