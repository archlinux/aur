# Maintainer: tocic <tocic at protonmail dot ch>

pkgname=doxide
pkgver=0.10.0
pkgrel=2
pkgdesc="Modern documentation for modern C++"
arch=("x86_64")
url="https://doxide.org"
license=("Apache-2.0")
depends=("libgcc" "libyaml" "libstdc++")
makedepends=("cmake" "git" "icu")
_tag=3812472b54a7b86ae480c27b2e4c4b460ed5d0e5 # git rev-parse v${pkgver}
source=("${pkgname}-${pkgver}::git+https://github.com/lawmurray/doxide.git#tag=${_tag}")
b2sums=("ed563bc7b53c78917f3c73e9d34b942f58cf327c071d21ce22aa8da709baa1c2dbabe3c0ebce22fd35a51f2651238b5bde303ac0d6c76b592eb84197941c7346")

pkgver() {
  git -C "${pkgname}-${pkgver}" describe --tags \
    | sed 's/^v//'
}

prepare() {
  git -C "${pkgname}-${pkgver}" submodule update \
    --depth=1 --init
}

build() {
  cmake -B "build/" -S "${pkgname}-${pkgver}" \
    -D CMAKE_BUILD_TYPE:STRING="Release" \
    -D CMAKE_CXX_FLAGS_RELEASE:STRING="-DNDEBUG" \
    -D CMAKE_C_FLAGS_RELEASE:STRING="-DNDEBUG" \
    -D CMAKE_INSTALL_PREFIX:PATH="/usr/" \
    -Wno-dev

  cmake --build "build/"
}

package() {
  DESTDIR="${pkgdir}" cmake --install "build/"
}
