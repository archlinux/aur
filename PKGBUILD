# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=armada-bin
pkgver=0.22.23
pkgrel=1
pkgdesc="CLI for Armada, a multi-cluster batch queuing system for Kubernetes"
arch=('x86_64' 'aarch64')
url="https://github.com/armadaproject/armada"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/armadactl_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/armadactl_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('1af1d7345074238cec8742ab78657946d41e99ef28a4a12e903ac5156c8d2b40')
sha256sums_aarch64=('2b6c559bdfd3c171c61b9da0be0d411c03241d61551b2a6c9f7cb07ccdf6a301')

package() {
  install -Dm755 "armadactl" "${pkgdir}/usr/bin/armadactl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
