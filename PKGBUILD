# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=etchdns-bin
pkgver=0.9.3
pkgrel=1
pkgdesc="DNS proxy with WebAssembly plugins"
arch=('x86_64')
url="https://github.com/DNSCrypt/EtchDNS"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/etchdns-${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('51f207e3032c485b6d97ea80cfdd7fb402624886a1d4148b426cd45a40c420dc')

package() {
  install -Dm755 "etchdns-${pkgver}-linux-x86_64/etchdns" "${pkgdir}/usr/bin/etchdns"
  install -Dm644 "etchdns-${pkgver}-linux-x86_64/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "etchdns-${pkgver}-linux-x86_64/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
