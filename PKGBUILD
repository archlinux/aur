# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=libgav1
pkgver=0.20.0
_abseil_ver=20220623.0
_gtest_ver=1.12.1
pkgrel=1
pkgdesc='A Main profile (0), High profile (1) and Professional profile (2) compliant AV1 decoder'
arch=('x86_64')
url='https://chromium.googlesource.com/codecs/libgav1/'
license=('Apache-2.0')
depends=(
    'glibc'
    'libgcc'
    'libstdc++')
makedepends=(
    'cmake'
    'git')
source=("git+https://chromium.googlesource.com/codecs/libgav1#tag=v${pkgver}"
        "git+https://github.com/abseil/abseil-cpp.git#tag=${_abseil_ver}"
        "git+https://github.com/google/googletest.git#tag=release-${_gtest_ver}")
sha256sums=('488513b955f90b0f965be248631fedab0f27714c49632eb58389c2ff18815199'
            'f0f90efec74a4b980701c6179c8d0d1914f049b1b2e97be5f9a99d18616a8cc9'
            '2acda2cf88e375a7638f521f25c61b308d0eae8a7e188a54fafa2f2c8c2a063f')

prepare() {
    mkdir -p libgav1/third_party
    ln -sf ../../abseil-cpp libgav1/third_party/abseil-cpp
    ln -sf ../../googletest libgav1/third_party/googletest
}

build() {
    cmake -B build -S libgav1 \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DLIBGAV1_ENABLE_TESTS:BOOL='ON' \
        -DLIBGAV1_THREADPOOL_USE_STD_MUTEX:STRING='1' \
        -Wno-author
    make -C build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
