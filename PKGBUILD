# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openasr-bin
pkgver=0.2.6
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
sha256sums_x86_64=('cd9c7b819519123161239cb5d13c1cc8d54e872f16d3b7dd565d926943fdc6d9')
sha256sums_aarch64=('1efdf59b4444019c2b6879eef9b68687b510658088f42ba7886bb049f7bdf6b5')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openasr-${pkgver}-linux-x86_64" ;;
    aarch64) _dir="openasr-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/openasr" "${pkgdir}/usr/bin/openasr"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
