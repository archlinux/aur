# Maintainer: Daniel Bermond <dbermond@archlinux.org>

pkgname=cs-crypto
pkgver=1.1.1
pkgrel=1
pkgdesc='C++ interface for calling existing cryptography libraries'
arch=('x86_64')
url='https://www.copperspice.com/'
license=('BSD-2-Clause')
makedepends=(
    'catch2-v2'
    'cmake')
source=("https://github.com/copperspice/cs_crypto/archive/crypto-${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('667df15caeaccc03db8fe86b41f1f7667030359f2e07675c9e5fb65ca4abb644')

build() {
    cmake -B build -S "cs_crypto-crypto-${pkgver}" \
        -DCMAKE_BUILD_TYPE:STRING='None' \
        -DCMAKE_INSTALL_PREFIX:PATH='/usr' \
        -DBUILD_TESTS:BOOL='ON' \
        -Wno-author
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    install -D -m644 "cs_crypto-crypto-${pkgver}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
