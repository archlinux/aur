# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-dashboard-bin
pkgver=0.19.0
pkgrel=1
pkgdesc="k9s-style TUI for managing Claude Code sessions via tmux"
arch=('x86_64' 'aarch64')
url="https://github.com/seunggabi/claude-dashboard"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/claude-dashboard_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/claude-dashboard_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('67266a16ee3dc7251981872b2655aa46302842abba5456d6cb4cf02a2913acfe')
sha256sums_aarch64=('6905d5a67f0ebde752247e1144af3439d9adf35af3bc5716a3303f16b6fa3b3d')

package() {
  install -Dm755 "claude-dashboard" "${pkgdir}/usr/bin/claude-dashboard"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
