# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=iron-proxy-bin
pkgver=0.67.0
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
sha256sums_x86_64=('fff4bee2890e98b017b3505583604c253db5c58c0ae6cb429b3eb64c85f538d9')
sha256sums_aarch64=('f2888f9e71a47f6420f8ec3707162a4b17807d390bba90fe9b80a173ff4fa4da')

package() {
  install -Dm755 "iron-proxy" "${pkgdir}/usr/bin/iron-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
