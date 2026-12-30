# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=instatic-bin
pkgver=1.1.0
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
sha256sums_x86_64=('31e017142aa7f3f0fbd7973cdf62fcc2d382fbe6ea39cc7ac8f76d0103c5296b')

package() {
  install -Dm755 "instatic-server-${pkgver}-linux-x64/instatic-server" "${pkgdir}/usr/bin/instatic-server"
  install -Dm644 "instatic-server-${pkgver}-linux-x64/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
