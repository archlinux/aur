# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openasr-bin
pkgver=0.2.8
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
sha256sums_x86_64=('fae581292b4a11ae5d4bfb26500c04ea29eb3f00394ce82278a4b372a31a9165')
sha256sums_aarch64=('77ff3ba86e8db19b4b18f847179c0273aaf6fae26665731e9cbc967e8c9bfcf8')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openasr-${pkgver}-linux-x86_64" ;;
    aarch64) _dir="openasr-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/openasr" "${pkgdir}/usr/bin/openasr"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
