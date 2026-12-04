# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tftp-proxy-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="A TFTP server that proxies request to an HTTP backend if a file is not found"
arch=('x86_64')
url="https://github.com/openfibernet/tftp-proxy"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tftp-proxy_${pkgver}_Linux_x86_64.tar.gz")
sha256sums_x86_64=('71c19a1996be54014ca9d989385352fd9c3fbb56a575e27e9c43d44b1c76bbce')

package() {
  install -Dm755 "tftp-proxy" "${pkgdir}/usr/bin/tftp-proxy"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
