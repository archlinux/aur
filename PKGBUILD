# Maintainer: Adrian Petrescu <adrian@apetre.sc>

pkgname=benzene-mohex
pkgver=1.0.1
pkgrel=4
pkgdesc='Computer Hex engine by UAlberta. Winner of 2015 ICGA Olympiad.'
arch=('x86_64')
url='https://github.com/apetresc/benzene'
license=('LGPL-3.0-or-later')
depends=('boost-libs' 'db' 'glibc' 'libgcc' 'libstdc++')
makedepends=('boost')
source=("benzene-$pkgver.tar.gz::https://github.com/apetresc/benzene/archive/v$pkgver.tar.gz"
        'fuego-1.1.tar.gz::https://github.com/apetresc/fuego/archive/v1.1.tar.gz'
        'mohex-paths.patch'
        'fuego-boost.patch'
        'benzene-modern.patch')
sha256sums=('bae6e37f290214de2f2dd627630072b4a021d04630d2d1f3d73152dfc6f11e48'
            '616daefa7e1d45da8c4b95c448b0a75648e64a0f7b0e8d4cf619ec455354e975'
            '0144c6f95eb6786e9d602723626f75f1e7b6ea92a155e141986249a7eda9e5ad'
            '63903ae9e8f3fa3461446872d208609cdb41a7e7a6752b06649ad622c9f97026'
            'e8b854177981c6909d99ae0d1a2a444f0d1a48891871dc1bf74cc9795c53e580')

prepare() {
  patch -d fuego-1.1 -p1 -i "$srcdir"/fuego-boost.patch

  cd benzene-$pkgver
  patch -p1 -i "$srcdir"/mohex-paths.patch
  patch -p1 -i "$srcdir"/benzene-modern.patch
  mv share/ice-patterns.txt share/mohex-ice-patterns.txt
  mv share/vc-captured-set.txt share/mohex-vc-captured-set.txt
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
  install -Dm755 src/mohex/mohex "$pkgdir"/usr/bin/mohex
  install -Dm644 -t "$pkgdir"/usr/share/benzene/ \
    share/mohex-ice-patterns.txt \
    share/mohex-vc-captured-set.txt \
    share/mohex-patterns.txt
}

