# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=flate-bin
pkgver=0.8.1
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
sha256sums_x86_64=('734e330e3c6c3ac3ac787b621047fc48897e90a1d6f8a0a14d7cb2941988b49e')
sha256sums_aarch64=('5c8603a54412bfccc48717b95327eca47c503302838ba38812f374b1d499706d')

package() {
  install -Dm755 "flate" "${pkgdir}/usr/bin/flate"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
