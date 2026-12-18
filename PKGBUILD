# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=instatic-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="The open-source alternative to Webflow, Framer and WordPress"
arch=('x86_64')
url="https://github.com/CoreBunch/Instatic"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/instatic-server-${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('8ad833848d2cf3aa63bb61c9603d5986e908fb410e6556a5a365f399c7b8f23f')

package() {
  install -Dm755 "instatic-server-${pkgver}-linux-x64/instatic-server" "${pkgdir}/usr/bin/instatic-server"
  install -Dm644 "instatic-server-${pkgver}-linux-x64/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
