#!/usr/bin/env bash
# Maintainer: zerou <zerou@staropensource.de>

pkgname=gendex
pkgver=1.0.2
pkgrel=2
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

prepare() {
    cd "gendex"
    git fetch
    git switch --detach v1.0.2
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
