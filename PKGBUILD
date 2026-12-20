# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nowen-video-bin
pkgver=1.3.9
pkgrel=1
pkgdesc="Self-hosted media server with TMDb metadata and HLS streaming"
arch=('x86_64' 'aarch64')
url="https://github.com/cropflre/nowen-video"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nowen-video-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nowen-video-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('670a632a82d4fab31d86d9a8c210bc2307d6dad726b38d833e422cd5f5750b88')
sha256sums_aarch64=('ad7383ef8ec5a2cad63f93ed45b3f9caef4e31fde2e6f60645d6632138137828')

package() {
  install -Dm755 "./nowen-video" "${pkgdir}/usr/bin/nowen-video"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
