# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cornercase-terminal-bin
pkgver=0.14.20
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
sha256sums_x86_64=('74a5e200bd266be14b5abe8f1d18c252cef4c1349a451a7bd9d2bb4f0b46a178')
sha256sums_aarch64=('20b254e9eb54bc842b9ac9a007b89c6de931202bee976d1922007b996eb10b88')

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
