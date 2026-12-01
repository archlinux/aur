# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=karmada-bin
pkgver=1.19.2
pkgrel=1
pkgdesc="Open, Multi-Cloud, Multi-Cluster Kubernetes Orchestration"
arch=('x86_64' 'aarch64')
url="https://github.com/karmada-io/karmada"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/karmadactl-linux-amd64.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/karmadactl-linux-arm64.tgz")
sha256sums_x86_64=('9b7a030b408177cdb78937c12bc06a3c7a28f83ab67c26664c4714a806161f4a')
sha256sums_aarch64=('8828f7581c7f335029bcb4a0959c9092c8f71c983510a1aedbcc88a5e6ff370f')

package() {
  install -Dm755 "karmadactl" "${pkgdir}/usr/bin/karmadactl"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
