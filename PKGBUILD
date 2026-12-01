# Maintainer: Sanzhar 04024004zh@gmail.com
pkgname=trex-c
pkgver=1.2
pkgrel=1
pkgdesc="A console game based on the Google T-Rex game"
arch=("x86_64")
url="https://github.com/StiveMan1/T-RexC"
license=("GNU")
depends=("glibc")
makedepends=("gcc")
source=("trex-c.c" "game_objects.h")
md5sums=('acc31f3ad0f9426e9bcb08bc48dfd07a'
         '8b728dac020cf731a2960db5efdeb1b4')

build() {
    cd "$srcdir"
    gcc -o "$pkgname" "$srcdir/trex-c.c" -lpthread -lm -O3
}

package() {
    install -Dm755 "$srcdir/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
