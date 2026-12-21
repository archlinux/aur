# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tmuxwatch-bin
pkgver=0.10.4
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
sha256sums_x86_64=('7350f6e67e646ff68e0bb9d498d7198c7737888ba46b408ae4e609f42977f7e8')
sha256sums_aarch64=('757ca0a42037823613009eeb17e84bcc3a5dbdc4ff96cd9ddcc281e53a828255')

package() {
  install -Dm755 "./tmuxwatch" "${pkgdir}/usr/bin/tmuxwatch"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "./README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
