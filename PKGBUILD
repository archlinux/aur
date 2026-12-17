# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubectl-rexec-bin
pkgver=0.3.10
pkgrel=1
pkgdesc="Audited kubectl exec"
arch=('x86_64' 'aarch64')
url="https://github.com/Adyen/kubectl-rexec"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kubectl-rexec_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kubectl-rexec_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('00d74878834a7d793e418439b8166b2dea9fcd134a4a7f2d208e3205a48795eb')
sha256sums_aarch64=('3d733c154f2ffd2448fd1f63a11edad3220abd1648d2d0792de8388b899865f8')

package() {
  install -Dm755 "kubectl-rexec" "${pkgdir}/usr/bin/kubectl-rexec"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
