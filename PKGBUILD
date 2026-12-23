# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=camsnap-bin
pkgver=0.6.6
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
sha256sums_x86_64=('79403eefefba2c8e90e15e02e374520c6dc9373ab392fd1a100ff4b28c470906')
sha256sums_aarch64=('1fb49c4adc5497a6fe7896e6aa0ecb661659b5aa2ebaf498739a63dc1ba8bbff')

package() {
  install -Dm755 "camsnap" "${pkgdir}/usr/bin/camsnap"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
