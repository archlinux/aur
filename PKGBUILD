# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=cabextract-git
pkgver=1.12.r27.g37cee20
pkgrel=1
pkgdesc="A program to extract Microsoft Cabinet files"
arch=('i686' 'x86_64')
url="https://www.cabextract.org.uk/"
license=('GPL-2.0-or-later')
depends=('glibc')
makedepends=('git')
provides=("cabextract=$pkgver")
conflicts=('cabextract')
source=("git+https://github.com/kyz/libmspack.git")
sha256sums=('SKIP')


pkgver() {
  cd "libmspack/cabextract"

  _tag=$(git tag -l --sort -v:refname | grep -E '^v?[0-9\.]+$' | head -n1)
  _rev=$(git rev-list --count "$_tag"..HEAD)
  _hash=$(git rev-parse --short HEAD)
  printf "%s.r%s.g%s" "$_tag" "$_rev" "$_hash" | sed 's/^v//'
}

build() {
  cd "libmspack/cabextract"

  autoreconf -fi
  ./configure \
    --prefix="/usr"
  make
}

check() {
  cd "libmspack/cabextract"

  #make check
}

package() {
  cd "libmspack/cabextract"

  make DESTDIR="$pkgdir" install
}
