# Maintainer: Andy Alt <arch_stanton5995 at proton.me>

pkgname=deucessh
_srcname=DeuceSSH
pkgver=1.1.0
pkgrel=1
pkgdesc="SSH client and server library"
arch=('x86_64')
url="https://github.com/RealDeuce/DeuceSSH"
license=('BSD-2-Clause')
depends=('openssl')
makedepends=('cmake')
provides=('libdeucessh.so')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('6f786ac36c683b425166b760addd8cc8edbc6422d39fc479cec0d86df0868825')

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
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}/docs" \
    "${_srcname}-${pkgver}"/docs/{api,authentication,channels,modules,protocol-notes}.md
  install -Dm644 -t "${pkgdir}/usr/share/doc/${pkgname}/examples" \
    "${_srcname}-${pkgver}"/examples/*
}
