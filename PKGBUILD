# Maintainer: Andy Alt <arch_stanton5995 at proton.me>

pkgname=deucessh
_srcname=DeuceSSH
pkgver=1.0.0
pkgrel=1
pkgdesc="SSH client and server library"
arch=('x86_64')
url="https://github.com/RealDeuce/DeuceSSH"
license=('BSD-2-Clause')
depends=('openssl')
makedepends=('cmake')
provides=('libdeucessh.so')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('464d7962d3c1badee196528b2b5645f756072f829fdcde3d37c75393694fedc2')

build() {
  local cmake_options=(
    -B build
    -S "${_srcname}-${pkgver}"
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX=/usr
    -DDEUCESSH_CRYPTO_BACKEND=OpenSSL
    -DDEUCESSH_BUILD_STATIC=OFF
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  install -Dm644 "${_srcname}-${pkgver}/README.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}/examples" \
    "${_srcname}-${pkgver}"/examples/*
}
