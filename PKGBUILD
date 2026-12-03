# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cornercase-terminal-bin
pkgver=0.14.15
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
sha256sums_x86_64=('9e26488688a0d7b3b5322738f195f0f4b2c1a4b4d87691cc5f9c093b33d15188')
sha256sums_aarch64=('716f3d3930df1f7dcd9f3ce6b08cde4b3496d229f6853a40fc40c387f6814c47')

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
