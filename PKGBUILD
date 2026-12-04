# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tplink-plug-exporter-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="TP-Link Smart Plug Prometheus Exporter"
arch=('x86_64' 'aarch64')
url="https://github.com/fffonion/tplink-plug-exporter"
license=('BSD-2-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tplink-plug-exporter_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tplink-plug-exporter_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('88c69f8242ca7e426f8948b8ac59052654d9c8f3108d622429d3a594a504588e')
sha256sums_aarch64=('1fb7efe4345886f10e0c8c88eab7a3f81d1909d7a63d4ead4d3a9007233bc813')

package() {
  install -Dm755 "tplink-plug-exporter" "${pkgdir}/usr/bin/tplink-plug-exporter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
