# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=xn-ptts-bin
pkgver=0.8.2
pkgrel=1
pkgdesc="Phonon text-to-speech inference using xn"
arch=('x86_64' 'aarch64')
url="https://github.com/gradium-ai/xn-ptts"
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/ptts-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/ptts-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('8d1bcbfbd187abb084eec15dde5709126194a6eb9a04f7e19a783cbfeb52a273')
sha256sums_aarch64=('32e560fa15229e754c452c52b924dd82b4c0b7ab51c106611e23e25a223761a0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ptts-${pkgver}-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="ptts-${pkgver}-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/ptts" "${pkgdir}/usr/bin/ptts"
  install -Dm644 "${_dir}/LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${_dir}/LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
