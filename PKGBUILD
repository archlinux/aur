# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kubectl-rexec-bin
pkgver=0.3.11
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
sha256sums_x86_64=('0572e94ef821579b41d88da120723664989a129637b9b1e68ba09dba32a4acaa')
sha256sums_aarch64=('3f8e5c28bb02313055c257cef0a20bb19246c96325f87dd7183f9f6ff9e4d0bd')

package() {
  install -Dm755 "kubectl-rexec" "${pkgdir}/usr/bin/kubectl-rexec"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
