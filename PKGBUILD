# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-dashboard-bin
pkgver=0.23.0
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
sha256sums_x86_64=('5c2969aaebf1504ff5b8f956af91de22b3a8aea6fd0cb4ac9dbc641c285eba22')
sha256sums_aarch64=('210bc9d865bfa18250e67b075adaf26d3117b1ebb27c5e5e3e1867d4d976deed')

package() {
  install -Dm755 "claude-dashboard" "${pkgdir}/usr/bin/claude-dashboard"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
