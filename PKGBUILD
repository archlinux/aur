#!/usr/bin/env bash
# Maintainer: zerou <zerou@staropensource.de>

pkgname=gendex
pkgver=1.0.1
pkgrel=1
pkgdesc="gendex generates directory index for you. It spits out static HTML files, is a single executable, is *fast* (as in sub-second fast), has tons of options, is FLOSS and and queer forever."
arch=("any")
url="https://git.staropensource.de/StarOpenSource/gendex.git"
license=("AGPL-3.0-or-later")
sha512sums=("SKIP")
source=("git+${url}")
makedepends=("gcc"
             "cmake"
             "ninja"
             "file")
depends=("file")
conflicts=("gendex")

prepare() {
    cd "gendex"
    git switch --detach v1.0.1
    git submodule update --init --recursive
}

build() {
    cd "gendex"
    mkdir -vp "build"
    cd "build"
    cmake .. -G Ninja -DCMAKE_BUILD_TYPE=RelWithDebInfo -DCMAKE_UNITY_BUILD=ON -DBUILD_SHARED_LIBS=OFF -DGENDEX_LIBMAGIC_DEFAULT_DB_PATH=/usr/share/file/misc/magic.mgc
    ninja
}

package() {
    cd "gendex"
    install -Dm755  build/gendex              "${pkgdir}/usr/bin/gendex"
    install -Ddm644 dist/templates            "${pkgdir}/usr/share/gendex/templates"
    install -Dm644  LICENSE                   "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644  dist/templates/LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/TEMPLATE_LICENSES"
}
