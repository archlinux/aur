# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=srecord-git
pkgver=1.65.r124.g6fa25239
pkgrel=1
pkgdesc="A collection of powerful tools for manipulating EPROM load files"
arch=('i686' 'x86_64')
url="https://srecord.sourceforge.net/"
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'libgcrypt')
makedepends=('git' 'cmake')
provides=("srecord=$pkgver")
conflicts=('srecord')
options=('staticlibs')
source=("git+https://git.code.sf.net/p/srecord/code")
sha256sums=('SKIP')


prepare() {
  cd "code"

  sed -i "s/add_subdirectory(doc)/#add_subdirectory(doc)/" "CMakeLists.txt"
}

pkgver() {
  cd "code"

  _tag=$(git tag -l --sort -v:refname | grep -E '^v?[0-9\.]+$' | head -n1)
  _rev=$(git rev-list --count "$_tag"..HEAD)
  _hash=$(git rev-parse --short HEAD)
  printf "%s.r%s.g%s" "$_tag" "$_rev" "$_hash" | sed 's/^v//'
}

build() {
  cd "code"

  cmake \
    -B "_build" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX="/usr" \
    -DCMAKE_INSTALL_LIBDIR="lib" \
    ./
  cmake --build "_build"
}

check() {
  cd "code"

  #cmake --build "_build" --target test
}

package() {
  cd "code"

  DESTDIR="$pkgdir" cmake --install "_build"
  find "$pkgdir/usr/lib" -not -name "liblib_srecord.a" -not -type d -delete
}
