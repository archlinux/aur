# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubectl-rexec-bin
pkgver=0.3.9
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
sha256sums_x86_64=('c624fa8f945541c95122fe18e546f50901c2c20bd47686627e2a27f7c0119ded')
sha256sums_aarch64=('c789dcaffff542aed20f1bcfc99587779091a08bcb2648d84692d755db3ab9d3')

package() {
  install -Dm755 "kubectl-rexec" "${pkgdir}/usr/bin/kubectl-rexec"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
