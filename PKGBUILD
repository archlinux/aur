# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=puls-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="System monitoring and management tool"
arch=('x86_64' 'aarch64')
url="https://github.com/word-sys/puls"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/puls-${pkgver}-x86_64-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/puls-${pkgver}-aarch64-linux-musl.tar.gz")
sha256sums_x86_64=('6c4e087d29c6e9770f0e80030f5d351e1051a756f1cc45da983caa7134d2d3c1')
sha256sums_aarch64=('0ecf875c2915cc3ff3e0a6b92598df356307a5902f226c13bec7b9380ac16238')

package() {
  install -Dm755 "puls" "${pkgdir}/usr/bin/puls"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
