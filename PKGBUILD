# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=armada-bin
pkgver=0.22.25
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
sha256sums_x86_64=('5fdd3b8e21c3d3612c88943f2c4ae057708149846b0dfc79374c865c089719d5')
sha256sums_aarch64=('0ef54af4b10431726da538f8f847d78b159c388018c291bd2ec4ad119aabc13d')

package() {
  install -Dm755 "armadactl" "${pkgdir}/usr/bin/armadactl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
