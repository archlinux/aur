#!/usr/bin/env bash
# Maintainer: zerou <zerou@staropensource.de>

pkgname=gendex-git
pkgver=v1.0.2.r0.98f3ded
pkgrel=1
pkgdesc="Generates directory indexes as static HTML files. Is fast (as in sub second), has tons of options, is FLOSS and and queer forever."
url="https://git.staropensource.de/StarOpenSource/gendex.git"
license=("AGPL-3.0-or-later")
arch=("any")

source=("gendex::git+${url}")
sha512sums=("SKIP")

makedepends=("gcc"
             "cmake"
             "ninja"
             "microsoft-gsl"
             "file"
             "argparse")
depends=("file")
conflicts=("gendex")

pkgver() {
    cd "gendex"
    git describe --long | sed 's/\([^-]*-\)g/r\1/;s/-/./g'
}

prepare() {
    cd "gendex"
    git fetch
    git switch --detach origin/develop
    git submodule update --init --recursive
}

build() {
    cd "gendex"
    cmake . -G Ninja \
      "-DCMAKE_BUILD_TYPE=RelWithDebInfo" "-DCMAKE_UNITY_BUILD=ON" "-DCMAKE_INSTALL_PREFIX=${pkgdir}/usr" \
      "-DGENDEX_LIBMAGIC_DEFAULT_DB_PATH=/usr/share/file/misc/magic.mgc" "-DGENDEX_DEPS_LIBMAGIC_PKGCONFIG=OFF" \
      -B build
    cd "build"
    ninja
}

package() {
    cd "gendex/build"
    ninja install
    mv -v "${pkgdir}/usr/share/licenses/gendex" "${pkgdir}/usr/share/licenses/${pkgname}"
}
