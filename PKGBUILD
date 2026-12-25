# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=qs
pkgver=0.4.0
pkgrel=1
pkgdesc='Library for encoding and decoding quadraphonic audio in QS Regular Matrix format'
arch=('any')
url='https://github.com/quarkquad/qs/'
license=('Apache-2.0')
makedepends=(
    'catch2'
    'cmake'
    'flac'
    'juce'
    'libvorbis')
source=("https://github.com/quarkquad/qs/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('9c577dc26fc06f7824edba39a01eed4918c7f967ec34ffb0bf0d12fe09d2ee35')

build() {
    cmake -B build -S "${pkgname}-${pkgver}" \
        -G 'Unix Makefiles' \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DQS_TESTS:BOOL='ON' \
        -Wno-author
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
}
