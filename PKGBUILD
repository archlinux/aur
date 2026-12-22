# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=camsnap-bin
pkgver=0.6.4
pkgrel=1
pkgdesc="Capture snapshots and clips and run motion detection on RTSP/ONVIF cameras"
arch=('x86_64' 'aarch64')
url="https://github.com/steipete/camsnap"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/camsnap_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/camsnap_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('a35d10b3e0c8c12b94fc5652449f48782ef3fcee1625cb929983cf5e0a4e2ea3')
sha256sums_aarch64=('7cc874d4477f34ea697c72ac2c54db64470030e5f55bbd1e519e11aef0ebe925')

package() {
  install -Dm755 "camsnap" "${pkgdir}/usr/bin/camsnap"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
