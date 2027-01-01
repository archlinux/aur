# Maintainer: Milkii Brewster <milkii on Freenode IRC>
maintaner="Milkii Brewster <milkii on Freenode IRC>"
_pkgname=poly.lv2
pkgname=$_pkgname-git
pkgdesc="A collection of LV2 plugins designed for modular / eurorack style use."
pkgver=r23.54ddc06
pkgrel=1
arch=(x86_64)
url="https://github.com/polyeffects/PolyLV2"
license=()
groups=('lv2plugins')
depends=('lv2')
makedepends=('git' 'boost')
provides=('poly.lv2')
conflicts=('poly.lv2')
source=($pkgname::git+https://github.com/polyeffects/PolyLV2)
md5sums=('SKIP')

pkgver() {
  cd "$pkgname"
  ( set -o pipefail
  git describe --long 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  )
}

prepare() {
  cd "$pkgname"
}

build() {
  cd "$pkgname"
  for d in */; do
    [[ -f "$d/Makefile" ]] || continue
    (cd "$d" && make)
  done
}

package() {
  cd "$pkgname"
  mkdir -p "$pkgdir/usr/lib/lv2/"
  for d in */; do
    [[ -d "$d/build" ]] || continue
    local bundle="${d%/}"
    install -dm755 "$pkgdir/usr/lib/lv2/$bundle"
    cp -a "$d/build/." "$pkgdir/usr/lib/lv2/$bundle/"
  done
}
