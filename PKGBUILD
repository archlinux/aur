# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kanban-md-bin
pkgver=0.40.0
pkgrel=1
pkgdesc="File-based kanban board for agent loops, with a CLI and TUI"
arch=('x86_64' 'aarch64')
url="https://github.com/antopolskiy/kanban-md"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kanban-md_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kanban-md_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('3e14d30e61ac1a3538b75592ec347707682181fa42f0b440f45ca81ee75d7568')
sha256sums_aarch64=('98be17feada6077c46dd57d78d204d27108b1d959c9abe9335607e940e1af8be')

package() {
  install -Dm755 "kanban-md" "${pkgdir}/usr/bin/kanban-md"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
