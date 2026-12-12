# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=armada-bin
pkgver=0.22.26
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
sha256sums_x86_64=('cf75e6d53234a9284208e6e8e7efe505fe59a660c163b08edd863fc08f04573d')
sha256sums_aarch64=('2d97d47d78befa7d7a934c49108855b8954dc6115b4a86704b572e0936ed1aa5')

package() {
  install -Dm755 "armadactl" "${pkgdir}/usr/bin/armadactl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
