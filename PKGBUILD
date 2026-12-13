# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cornercase-terminal-bin
pkgver=0.14.31
pkgrel=1
pkgdesc="A terminal multiplexer for projects, git worktrees and coding agents, driven by the mouse"
arch=('x86_64' 'aarch64')
url="https://github.com/usecornercase/cornercase-terminal"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/cornercase-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/cornercase-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('bc3aa0d6923ea66a5fc5720543c442033fcb1a62e25b86bd6659ede45a1061bb')
sha256sums_aarch64=('4bf8d344a87f0efce18bad5b9720e23acb59b0b888dc75c324c4a2e7c0a46f8a')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cornercase-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="cornercase-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/cornercase" "${pkgdir}/usr/bin/cornercase"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-CROSSTERM" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
