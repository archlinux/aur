# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=processanalyzer
pkgver=1.0.0
pkgrel=1
pkgdesc='List, filter and rank Linux processes, inspect one in detail, and report system figures as text or JSON'
arch=('x86_64')
url='https://github.com/eserlxl/processAnalyzer'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('cmake' 'ninja')
checkdepends=('gtest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('28b5b8dd5cfe32319010d29a7cd1c6d1fbf6743a4708c563decc0c5e552668ccb3fc8fb025f7d3fdb083c8c281b32634a17d79e6608e4628d33779ae3bb66c73')

build() {
    # A warning of a compiler newer than the release must not stop the build.
    cmake -B build -S "processAnalyzer-$pkgver" -G Ninja --compile-no-warning-as-error \
        -DCMAKE_BUILD_TYPE=None -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_CXX_CLANG_TIDY= \
        -DBUILD_TESTING=OFF
    cmake --build build
}

check() {
    cmake --compile-no-warning-as-error -DBUILD_TESTING=ON -DCMAKE_REQUIRE_FIND_PACKAGE_GTest=ON build
    cmake --build build
    # The left out test builds a second project that embeds the library.
    ctest --test-dir build -E EmbedsInAnotherProject --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
