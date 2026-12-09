# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nowen-video-bin
pkgver=1.3.8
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
sha256sums_x86_64=('136d10f531959d9dc766e641c53af85fa27c2c55d890fc81134efb68d04902f4')
sha256sums_aarch64=('fa835e97a855256fe935b6a0e0b8335ef794f1df2e1706d0db31c686dadc623a')

package() {
  install -Dm755 "./nowen-video" "${pkgdir}/usr/bin/nowen-video"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
