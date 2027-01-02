# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=monbooru-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Self-hosted booru-style gallery for personal image collections"
arch=('x86_64' 'aarch64')
url="https://github.com/monbooru/monbooru"
license=('AGPL-3.0-only')
optdepends=('ffmpeg: thumbnails and previews for video, AVIF and JPEG XL')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/monbooru_${pkgver}_portable_lite_linux_amd64.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/monbooru_${pkgver}_portable_lite_linux_arm64.tar.xz")
sha256sums_x86_64=('d7ff16b60148a762f0e60bba4801fba3c7e8c77edefde40dd3335a5dd54a80eb')
sha256sums_aarch64=('c595ff18a5a00fa381099a2e2a7d5d71da7ab742917a253faa4bd897876bfb79')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="monbooru_${pkgver}_portable_lite_linux_amd64" ;;
    aarch64) _dir="monbooru_${pkgver}_portable_lite_linux_arm64" ;;
  esac
  install -Dm755 "${_dir}/monbooru" "${pkgdir}/usr/bin/monbooru"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
