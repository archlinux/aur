# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubectl-rexec-bin
pkgver=0.3.13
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
sha256sums_x86_64=('aaa5b398e2fc6fd1261f96b1afe296638861f73e77b32bcf123f0552abffb22b')
sha256sums_aarch64=('08548af579cca44707e302f3c15d20606db6944d6a94106cb4f2873b86e7ba00')

package() {
  install -Dm755 "kubectl-rexec" "${pkgdir}/usr/bin/kubectl-rexec"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
