# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=instatic-bin
pkgver=1.1.1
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
sha256sums_x86_64=('49810a23b0ff95e4ef4c6f6cf81b7580a0547bd8d32ca3e02e2509283d4ca149')

package() {
  install -Dm755 "instatic-server-${pkgver}-linux-x64/instatic-server" "${pkgdir}/usr/bin/instatic-server"
  install -Dm644 "instatic-server-${pkgver}-linux-x64/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
