# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=iron-proxy-bin
pkgver=0.65.0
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
sha256sums_x86_64=('85df37d1a916216366e32d519a2771b35025dbceb30314850d1086dc4392962e')
sha256sums_aarch64=('995d37cf04fa5b90e7be872a86dc01b0c3232cf7b224382266bcf3fe888de2bb')

package() {
  install -Dm755 "iron-proxy" "${pkgdir}/usr/bin/iron-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
