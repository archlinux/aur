# Maintainer: Chocobo1 <chocobo1 AT archlinux DOT net>

pkgname=x86-simd-sort-git
pkgver=8.0.r0.ga96a61d
pkgrel=1
pkgdesc="C++ template library for high performance SIMD based sorting algorithms"
arch=('i686' 'x86_64')
url="https://github.com/numpy/x86-simd-sort"
license=('BSD-3-Clause')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('git' 'meson')
provides=("x86-simd-sort=$pkgver" 'libx86simdsortcpp.so')
conflicts=('x86-simd-sort')
source=("git+https://github.com/numpy/x86-simd-sort.git")
sha256sums=('SKIP')


pkgver() {
  cd "x86-simd-sort"

  _tag=$(git tag -l --sort -v:refname | grep -E '^v?[0-9\.]+$' | head -n1)
  _rev=$(git rev-list --count "$_tag"..HEAD)
  _hash=$(git rev-parse --short HEAD)
  printf "%s.r%s.g%s" "$_tag" "$_rev" "$_hash" | sed 's/^v//'
}

build() {
  cd "x86-simd-sort"

  meson setup \
    --buildtype=plain \
    --prefix="/usr" \
    --sbindir="bin" \
    -Ddefault_library="both" \
    "_build"
  meson compile -C "_build"
}

check() {
  cd "x86-simd-sort"

  #meson test -C "_build"
}

package() {
  cd "x86-simd-sort"

  meson install -C "_build" --destdir "$pkgdir"
  install -Dm644 "LICENSE.md" -t "$pkgdir/usr/share/licenses/x86-simd-sort"
}

