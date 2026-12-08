# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=samyama-graph-bin
pkgver=1.19.0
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
sha256sums_x86_64=('ef0baae43935df76b5e9b9fe31de3ea934b6c55940e9b4f00ba88f4ae72dcafd')
sha256sums_aarch64=('6aa71e1238099f4664f617e39e10c4f97cd55ed62666a009b2a6370f0a4ac972')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="samyama-v${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="samyama-v${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/samyama" "${pkgdir}/usr/bin/samyama"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
