# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flate-bin
pkgver=0.8.2
pkgrel=1
pkgdesc="Inflate, validate and diff Flux resources"
arch=('x86_64' 'aarch64')
url="https://github.com/home-operations/flate"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/flate_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/flate_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('04ace7eae3a7f4ed3b3636ce08aeb5f5146866476501005c820efbde0656f2a1')
sha256sums_aarch64=('f7397ec4f0bc5dd490619497338c04b0771a59814c875be104def7dc3c26e741')

package() {
  install -Dm755 "flate" "${pkgdir}/usr/bin/flate"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
