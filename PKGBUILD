# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=atlassian-tui-bin
pkgver=0.12.2
pkgrel=1
pkgdesc="Jira and Confluence in the terminal with a TUI, CLI, HTTP API and read-only MCP mode"
arch=('x86_64' 'aarch64')
url="https://github.com/BiteFoundry/atlassian"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/atlassian-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/atlassian-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('712bde75245c905adc0121a031427842a1c2339e4cab51159f3e1151125aa6b9')
sha256sums_aarch64=('29b9576fe6c55e27be88701c089d769967f6ccfb8a6c3f2613b58ff4abeb5e7d')

package() {
  install -Dm755 "atlassian" "${pkgdir}/usr/bin/atlassian"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
