# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-dashboard-bin
pkgver=0.24.0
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
sha256sums_x86_64=('8a1ef6102971ce8d8686e397a7cf651ba38f0bc9fd05192f0c3913fd00ddba1c')
sha256sums_aarch64=('1cda590fb7ad035c4ca21a583396d84d89fb0a5b58a1ce19b4a37dabf97db765')

package() {
  install -Dm755 "claude-dashboard" "${pkgdir}/usr/bin/claude-dashboard"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
