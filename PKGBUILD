# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=libmspack-git
pkgver=1.12.r27.g37cee20
pkgrel=1
pkgdesc="A library for Microsoft compression formats"
arch=('i686' 'x86_64')
url="https://www.cabextract.org.uk/libmspack/"
license=('LGPL-2.1-or-later')
depends=('glibc')
makedepends=('git')
provides=("libmspack=$pkgver" 'libmspack.so')
conflicts=('libmspack')
options=('staticlibs')
source=("git+https://github.com/kyz/libmspack.git")
sha256sums=('SKIP')


pkgver() {
  cd "libmspack/libmspack"

  _tag=$(git tag -l --sort -v:refname | grep -E '^v?[0-9\.]+$' | head -n1)
  _rev=$(git rev-list --count "$_tag"..HEAD)
  _hash=$(git rev-parse --short HEAD)
  printf "%s.r%s.g%s" "$_tag" "$_rev" "$_hash" | sed 's/^v//'
}

build() {
  cd "libmspack/libmspack"

  ./autogen.sh
  ./configure \
    --prefix="/usr"
  make
}

check() {
  cd "libmspack/libmspack"

  #make check
}

package() {
  cd "libmspack/libmspack"

  make DESTDIR="$pkgdir" install
}
