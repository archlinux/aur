# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=openasr-bin
pkgver=0.2.0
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
sha256sums_x86_64=('e61b6174f760a9df38e7ca4ebe9e06ae91108a4618fd57fc511617e85771604f')
sha256sums_aarch64=('2fd23158a7240f488d85c58a32f29dc500cdeafa6fc565af27dfd20a178b9ed0')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="openasr-${pkgver}-linux-x86_64" ;;
    aarch64) _dir="openasr-${pkgver}-linux-arm64" ;;
  esac
  install -Dm755 "${_dir}/openasr" "${pkgdir}/usr/bin/openasr"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
