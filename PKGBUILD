# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=claude-dashboard-bin
pkgver=0.22.1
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
sha256sums_x86_64=('c34127e88fab9dd9025a64fa25870de421aff0096f13845a4512c50e9a442f95')
sha256sums_aarch64=('016c8d7cbd8a463cb6b31c3d15728a920bcdca1dfc18f56112037546939219d1')

package() {
  install -Dm755 "claude-dashboard" "${pkgdir}/usr/bin/claude-dashboard"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
