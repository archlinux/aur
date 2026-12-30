# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nowen-video-bin
pkgver=1.4.1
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
sha256sums_x86_64=('c85676f5ca5747ae5f38454d545916c6422fcbfb2ae8b42eb8cfd8b87a00783a')
sha256sums_aarch64=('b01bb6267fa84c5bd209f8ce6736cca69fbdf569d39973caa1b5d308f88b14df')

package() {
  install -Dm755 "./nowen-video" "${pkgdir}/usr/bin/nowen-video"
  install -Dm644 "./LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
