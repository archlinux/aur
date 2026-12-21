#!/usr/bin/env bash
# Maintainer: zerou <zerou@staropensource.de>

pkgname=minlib-git
pkgver=v0.0.2.r7.973ca12
pkgrel=1
pkgdesc="Small collection of useful C++ single header libraries"
url="https://git.staropensource.de/StarOpenSource/minlib.git"
license=("AGPL-3.0-or-later")
arch=("any")

source=("minlib::git+${url}")
sha512sums=("SKIP")

makedepends=("git"
             "gcc"
             "cmake"
             "ninja")
depends=("glibc"
         "libstdc++"
         "libgcc")
conflicts=("minlib")

options=("!debug")


pkgver() {
    cd "minlib"
    git describe --long | sed 's/\([^-]*-\)g/r\1/;s/-/./g'
}


prepare() {
  # Checkout minlib
  cd "minlib"
  git fetch
}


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
