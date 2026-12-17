# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=samyama-graph-bin
pkgver=1.20.0
pkgrel=1
pkgdesc="Graph and vector database with OpenCypher and vector search"
arch=('x86_64' 'aarch64')
url="https://github.com/samyama-ai/samyama-graph"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/samyama-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/samyama-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d417d36abf1df8dd013b6a56c248c055828d63f2d51c2a0fd6bf5e5291c211b7')
sha256sums_aarch64=('1976941621be79a1a291ae9d4c05a9a50a0885d2b1a98dd6de339b82ef1ad461')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="samyama-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="samyama-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/samyama" "${pkgdir}/usr/bin/samyama"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
