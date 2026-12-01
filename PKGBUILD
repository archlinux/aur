# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agentic-orchestrator-bin
pkgver=0.163.0
pkgrel=1
pkgdesc="Turn a goal into a supervised AI agent run"
arch=('x86_64' 'aarch64')
url="https://github.com/doordash-oss/agentic-orchestrator"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agentic-orchestrator_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agentic-orchestrator_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b8b02148057a7b472069db6d4503845c648b5ba5cc4fe5e4e8b1af6df9da3202')
sha256sums_aarch64=('f77cb4260d78dc4f9f13ce49a9d3a0d758bda3fbe7b440116d431064dafe9e88')

package() {
  install -Dm755 "agentico" "${pkgdir}/usr/bin/agentico"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
