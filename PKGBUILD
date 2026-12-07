# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=go-avahi-cname-bin
pkgver=3.0.0
pkgrel=1
pkgdesc="Publish mDNS subdomains for your machine"
arch=('x86_64' 'aarch64')
url="https://github.com/grishy/go-avahi-cname"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/go-avahi-cname_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/go-avahi-cname_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8e02b0764f88b1cb3f127c3520a1bf5ed572b24c0cfeb77f9df1889647fb23bd')
sha256sums_aarch64=('0128022c78c26681627d7837721f583220b3e36dba40b4f5ed7b570a839ca35b')

package() {
  install -Dm755 "go-avahi-cname" "${pkgdir}/usr/bin/go-avahi-cname"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
