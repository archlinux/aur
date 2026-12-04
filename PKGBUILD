# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=secsipidx-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Secure SIP Identity Extensions - IETF STIR/SHAKEN - CLI/REST API tool and C library"
arch=('x86_64' 'aarch64')
url="https://github.com/asipto/secsipidx"
license=('BSD-3-Clause-Clear')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/secsipidx-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/secsipidx-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('5d6db057668808cb155a1b0ab80669e3e8dc5de77f0d0ceb4c8ea8f81ffd6dc7')
sha256sums_aarch64=('e5fd4943916beca1bac9aa17a9ba258e0eeaf8ba1cf7a8b34332f73844a63f5f')

package() {
  install -Dm755 "./secsipidx" "${pkgdir}/usr/bin/secsipidx"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "./secsipidx.1" -t "${pkgdir}/usr/share/man/man1"
}
