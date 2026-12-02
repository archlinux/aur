# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=script_exporter-bin
pkgver=3.3.1
pkgrel=1
pkgdesc="Prometheus exporter that runs scripts and collects metrics from their output"
arch=('x86_64' 'aarch64')
url="https://github.com/ricoberger/script_exporter"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/ricoberger/script_exporter/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/script_exporter-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/script_exporter-linux-arm64.tar.gz")
sha256sums=('7da7a3ddaff23e9841c73643f3b2e1fa35476933c1883ffdf54bf9422111b8a8')
sha256sums_x86_64=('0a0fb70eb846192995dffed966f92ab7f207147b710817672bc3b407d1e1e5e8')
sha256sums_aarch64=('59234f1de0a9df9c8d00d689509efa5af6e108a781dc0ff00472424e5a1e3818')

package() {
  install -Dm755 "script_exporter" "${pkgdir}/usr/bin/script_exporter"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
