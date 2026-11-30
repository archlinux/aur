# Maintainer: Sanzhar 04024004zh@gmail.com
pkgname=trex-c
pkgver=1.1
pkgrel=2
pkgdesc="A console game based on the Google T-Rex game"
arch=("x86_64")
url="https://github.com/StiveMan1/T-RexC"
license=("GNU")
depends=("glibc")
makedepends=("gcc")
source=("trex-c.c" "game_objects.h")
md5sums=('8554e6e53feb23a3df94857fda0ab437'
         '8b728dac020cf731a2960db5efdeb1b4')

build() {
    cd "$srcdir"
    gcc -o "$pkgname" "$srcdir/trex-c.c" -lpthread -lm -O3
}

package() {
    install -Dm755 "$srcdir/$pkgname" "$pkgdir/usr/bin/$pkgname"
}
