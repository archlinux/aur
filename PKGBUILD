# Maintainer: Adrian Petrescu <adrian@apetre.sc>

pkgname=benzene-wolve
pkgver=1.0.1
pkgrel=4
pkgdesc='Computer Hex engine by UAlberta. Winner of 2008 ICGA Olympiad.'
arch=('x86_64')
url='https://github.com/apetresc/benzene'
license=('LGPL-3.0-or-later')
depends=('boost-libs' 'db' 'glibc' 'libgcc' 'libstdc++')
makedepends=('boost')
source=("benzene-$pkgver.tar.gz::https://github.com/apetresc/benzene/archive/v$pkgver.tar.gz"
        'fuego-1.1.tar.gz::https://github.com/apetresc/fuego/archive/v1.1.tar.gz'
        'wolve-paths.patch'
        'fuego-boost.patch'
        'benzene-modern.patch')
sha256sums=('bae6e37f290214de2f2dd627630072b4a021d04630d2d1f3d73152dfc6f11e48'
            '616daefa7e1d45da8c4b95c448b0a75648e64a0f7b0e8d4cf619ec455354e975'
            'bb94f6dd54fbc73e86ea763f408723cf35dcbd3677995cf376f4b9ee5ec43439'
            '63903ae9e8f3fa3461446872d208609cdb41a7e7a6752b06649ad622c9f97026'
            'e8b854177981c6909d99ae0d1a2a444f0d1a48891871dc1bf74cc9795c53e580')

prepare() {
  patch -d fuego-1.1 -p1 -i "$srcdir"/fuego-boost.patch

  cd benzene-$pkgver
  patch -p1 -i "$srcdir"/wolve-paths.patch
  patch -p1 -i "$srcdir"/benzene-modern.patch
  mv share/ice-patterns.txt share/wolve-ice-patterns.txt
  mv share/vc-captured-set.txt share/wolve-vc-captured-set.txt
}

build() {
  cd fuego-1.1
  autoreconf -i
  ./configure
  make

  cd ../benzene-$pkgver
  autoreconf -i
  ./configure --prefix=/usr --with-fuego-root="$srcdir"/fuego-1.1 --enable-upto19x19
  make
}

check() {
  cd benzene-$pkgver
  make check
}

package() {
  cd benzene-$pkgver
  install -Dm755 src/wolve/wolve "$pkgdir"/usr/bin/wolve
  install -Dm644 -t "$pkgdir"/usr/share/benzene/ \
    share/wolve-ice-patterns.txt \
    share/wolve-vc-captured-set.txt \
    share/wolve-cache-book.txt
}

