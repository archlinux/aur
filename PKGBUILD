# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=wado-bin
pkgver=0.0.51
pkgrel=1
pkgdesc="Wado programming language"
arch=('x86_64' 'aarch64')
url="https://github.com/wado-lang/wado"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/wado-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/wado-linux-aarch64.tar.gz")
sha256sums_x86_64=('b9cefbbc0807d86d490fe5bf9bb527a7201f0b09c27142902a6b9ada028d51b9')
sha256sums_aarch64=('70a2cf2d4027e50b1f1fe77068f349459f4305d3b542a5343cdfbb5fb00acb85')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="wado-linux-x86_64" ;;
    aarch64) _dir="wado-linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/wado" "${pkgdir}/usr/bin/wado"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
