# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=lame-altivec
pkgver=4.1
pkgrel=1
pkgdesc="AltiVec/SSE optimized LAME encoder"
arch=('i686' 'x86_64')
url="https://tmkk.undo.jp/lame/index_e.html"
license=('LGPL-2.0-or-later')
depends=('glibc' lib{mpg123,ncursesw}.so)
makedepends=('nasm' 'mpg123' 'ncurses')
provides=("lame=$pkgver" 'libmp3lame.so')
conflicts=('lame')
options=('staticlibs')
source=("https://downloads.sourceforge.net/project/lame/lame/$pkgver/lame-$pkgver.tar.gz"
        "https://tmkk.undo.jp/lame/lame-4.1-sse-20261210.diff")
sha256sums=('9e429838b6f7d222c1c8b13aba22adf51a3dbb5e85ef835a1a9dc3d17967bb11'
            '353ab6f4b20f21fbcf4c0ec4bd4b50fd246ba8e381b24b091278a93c8011e9f1')


prepare() {
  cd "lame-$pkgver"

  patch -Np0 -i "$srcdir/lame-4.1-sse-20261210.diff"
}

build() {
  cd "lame-$pkgver"

  CFLAGS="$CFLAGS -Wno-error=implicit-function-declaration -Wno-error=incompatible-pointer-types" \
  ./configure \
    --prefix="/usr" \
    --enable-mp3rtp \
    --enable-nasm
  make
}

check() {
  cd "lame-$pkgver"

  #make test
}

package() {
  cd "lame-$pkgver"

  make DESTDIR="$pkgdir" install
}
