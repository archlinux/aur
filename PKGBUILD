# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=iron-proxy-bin
pkgver=0.69.0
pkgrel=1
pkgdesc="Egress firewall for untrusted workloads"
arch=('x86_64' 'aarch64')
url="https://github.com/paradigmxyz/iron-proxy"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/iron-proxy_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/iron-proxy_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('d5c4483255522a1efecd992ae038a9935299fb0113faed397b21b3faabb5b224')
sha256sums_aarch64=('39a1317e00b76c862d6a72738fe91a4cb94dd2c59e1375235f198a40ca17daeb')

package() {
  install -Dm755 "iron-proxy" "${pkgdir}/usr/bin/iron-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
