# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openasr-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="Local-first speech-to-text with no cloud or telemetry"
arch=('x86_64' 'aarch64')
url="https://github.com/QuintinShaw/openasr"
license=('Apache-2.0')
depends=('alsa-lib' 'glibc' 'libgcc' 'libgomp' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/openasr-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/openasr-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('92854fd89183e7b92b1e60a55f80a34d05b17715f2daef96768facfb1cba1d77')
sha256sums_aarch64=('b3054fed58c6ca74252f1a63833234bbc225be2ff2007291e79dcfe3ace0dbe3')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openasr-${pkgver}-linux-x86_64" ;;
    aarch64) _dir="openasr-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/openasr" "${pkgdir}/usr/bin/openasr"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
