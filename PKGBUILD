# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=calert-bin
_pkgname=calert
pkgver=2.5.0
pkgrel=1
pkgdesc="Send Prometheus Alertmanager notifications to Google Chat"
arch=('x86_64' 'aarch64')
url="https://github.com/mr-karan/calert"
license=('MIT')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/calert_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/calert_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('d7d5062bbd0cafa73b17f0fec51b4c4383214b483cd1280ceb68a817c674bea6')
sha256sums_aarch64=('44445397322246a06e16af2335d72a063f0bd46f73a64799a3335fa4d16f2717')

package() {
  install -Dm755 calert.bin "${pkgdir}/usr/bin/calert"
  install -Dm644 static/*.tmpl -t "${pkgdir}/usr/share/calert/static/"
  install -Dm644 config.sample.toml -t "${pkgdir}/usr/share/doc/${pkgname}/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
