# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=iron-proxy-bin
pkgver=0.62.0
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
sha256sums_x86_64=('2832921542da357515abc98153fb45fe9edb400fa5adcb8f75a4e241ebe5d280')
sha256sums_aarch64=('0a695bc40a0c54f6fc4237e95f18f324ecae212b714913d751ee6e552f15bc35')

package() {
  install -Dm755 "iron-proxy" "${pkgdir}/usr/bin/iron-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
