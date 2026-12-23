# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tmuxwatch-bin
pkgver=0.10.5
pkgrel=1
pkgdesc="TUI to watch tmux sessions"
arch=('x86_64' 'aarch64')
url="https://github.com/steipete/tmuxwatch"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tmuxwatch_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tmuxwatch_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('5f41fe345beb3a07fa56207d97a61769cc19749fc50fc02c6b7f83c9fa158e94')
sha256sums_aarch64=('63d4e609d0eecb534919f88a44253bbf7c4eadf4e2760dfc949f86c3fc300c45')

package() {
  install -Dm755 "./tmuxwatch" "${pkgdir}/usr/bin/tmuxwatch"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
