# Maintainer: Eser KUBALI <eserlxl@gmail.com>

pkgname=processanalyzer
pkgver=1.1.0
pkgrel=1
pkgdesc='List, filter and rank Linux processes, inspect one in detail, and report system figures as text or JSON'
arch=('x86_64')
url='https://github.com/eserlxl/processAnalyzer'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++')
makedepends=('cmake' 'ninja')
checkdepends=('gtest')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('cbdd099a2df91eb81f2d15e0ac6c5d7d3e538be073289db6a16eba64f6c2b641821698dcb8d28604758163d0cb5256289d5092645e457eed09cee64ba2880295')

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
