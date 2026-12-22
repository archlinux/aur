# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=samyama-graph-bin
pkgver=1.21.0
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
sha256sums_x86_64=('29e2b461935b8bde4258c931355b356aeb29364ba6ac704fd76c59432dc46030')
sha256sums_aarch64=('71e1fd8150fa1cc70138efb89d2f54325fa55e7ecb0b841e0ff2dcb67a92a9f8')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="samyama-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="samyama-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/samyama" "${pkgdir}/usr/bin/samyama"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
