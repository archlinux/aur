# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=samyama-graph-bin
pkgver=1.18.0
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
sha256sums_x86_64=('e40c183c1ce3e1471685730ba901851163af363b2b3aa7a197082866a5962bf4')
sha256sums_aarch64=('b1dddc1a13f4cc98a8d942d10172e36a136ee2783fea40272dde66b7c6fb6228')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="samyama-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="samyama-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/samyama" "${pkgdir}/usr/bin/samyama"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
