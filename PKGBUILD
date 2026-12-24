# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agentic-orchestrator-bin
pkgver=0.164.0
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
sha256sums_x86_64=('a0dff132aad5d2ea4645faad48078ff2fb6db1d754e2a9fd234de785b6ab419c')
sha256sums_aarch64=('11cc0e1541a4a51881f7658c3389cc23ab364cf0b431f690865492d27363052d')

package() {
  install -Dm755 "agentico" "${pkgdir}/usr/bin/agentico"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
