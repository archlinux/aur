#!/usr/bin/env bash
# Maintainer: zerou <zerou@staropensource.de>

pkgname=minlib
pkgver=0.0.3
pkgrel=1
pkgdesc="Small collection of useful C++ single header libraries"
url="https://git.staropensource.de/StarOpenSource/minlib.git"
license=("AGPL-3.0-or-later")
arch=("any")

source=("minlib-${pkgver}.tar.gz::https://git.staropensource.de/StarOpenSource/minlib/archive/v0.0.3.tar.gz")
sha512sums=("48476de5fb9ce2df112fdaabfad216f41daf89fe1e1be3ffef1961a8a9ab5d8f91a2b5118df97bb548a9eb92bf349728de4a5a99f07fd0c9419d819ccb0af485")

makedepends=("gcc"
             "cmake"
             "ninja")
depends=("glibc"
         "libstdc++"
         "libgcc")
conflicts=("minlib")

options=("!debug")


build() {
  export "CFLAGS=${CFLAGS} -DNDEBUG"
  
  local cmake_options=(
    "-G Ninja"
    "-S minlib"
    "-Wno-author"
    
    "-DBUILD_SHARED_LIBS=ON"
    "-DCMAKE_UNITY_BUILD=ON"
    "-DCMAKE_INSTALL_PREFIX=/usr"
    
    "-DMINLIB_DEBUG=OFF"
    "-DMINLIB_DEV=OFF"
    "-DMINLIB_DEPS_SANMAKE=OFF"
  )
  
  cmake "${cmake_options[@]}" -B "build"
  cmake --build "build"
}


package() {
  DESTDIR="${pkgdir}" cmake --install "build"
  mv -v "${pkgdir}/usr/share/licenses/minlib" "${pkgdir}/usr/share/licenses/${pkgname}" || true
}
