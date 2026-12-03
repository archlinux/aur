# maintainer: luka null <lukadevnull@vivaldi.net>
# old maintainer: Alexey Kh <aur@devass.club>
pkgname=pg_textsearch
pkgver=1.6.0
pkgrel=1
pkgdesc='Modern ranked full-text search for PostgreSQL (BM25)'
arch=('x86_64')
url='https://github.com/timescale/pg_textsearch'
license=('PostgreSQL')
depends=('postgresql')
makedepends=('make' 'gcc' 'clang' 'llvm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('83e455d462304bea03afc25fd92925c8e67551936e378903d9245d932d9a05b0')

build() {
  cd "$pkgname-$pkgver"
  make
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" install
}
