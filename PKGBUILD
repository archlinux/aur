# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=k4s-bin
pkgver=1.2.0
pkgrel=1
pkgdesc="kubectl-aware TUI for Kubernetes and k3s that shows the kubectl equivalent of each action"
arch=('x86_64' 'aarch64')
url="https://github.com/lywwkka-ad/k4s"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/k4s_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/k4s_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('41ef8c1010b0a9452cfbd603ecbee7c296195cddb3e26a8d3bfcd6e58e64df6b')
sha256sums_aarch64=('90e0081d3bbe6e462d90fd653652879bcea1ce4e43344e8923bf1562df8d7214')

package() {
  install -Dm755 "k4s" "${pkgdir}/usr/bin/k4s"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
