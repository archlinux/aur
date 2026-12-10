# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cornercase-terminal-bin
pkgver=0.14.27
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
sha256sums_x86_64=('92451f5c530e969c1a22a67313c349db047ab2805966c9640a67830b8a60a6fd')
sha256sums_aarch64=('bbe6edc87a1b20524be5fd21d0bccc6f242cb61abd134ea2180a996f88424b9b')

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
