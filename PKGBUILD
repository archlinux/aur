# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=libgav1-git
pkgver=0.20.0.r25.ga0774c7f
pkgrel=1
pkgdesc='A Main profile (0), High profile (1) and Professional profile (2) compliant AV1 decoder (git version)'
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
provides=('libgav1')
conflicts=('libgav1')
source=('git+https://chromium.googlesource.com/codecs/libgav1'
        'git+https://github.com/abseil/abseil-cpp.git'
        'git+https://github.com/google/googletest.git')
sha256sums=('SKIP'
            'SKIP'
            'SKIP')

prepare() {
    mkdir -p libgav1/third_party
    ln -sf ../../abseil-cpp libgav1/third_party/abseil-cpp
    ln -sf ../../googletest libgav1/third_party/googletest
}

pkgver() {
    git -C libgav1 describe --long --tags | sed 's/\([^-]*-g\)/r\1/;s/-/./g;s/^v//'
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
