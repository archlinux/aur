# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=jscpd-bin
pkgver=5.4.4
pkgrel=1
pkgdesc="Copy/paste detector for source code"
arch=('x86_64' 'aarch64')
url="https://github.com/kucherenko/jscpd"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/jscpd-linux-x64-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/jscpd-linux-arm64-gnu.tar.gz")
sha256sums_x86_64=('14c45e3a679b358548d7c27b2c495bb24cd11bd2619b65cbe4dacffca9655941')
sha256sums_aarch64=('3cfb392fbc50bc7eb095dee131e59816cc6b7f9c2ecc67bcf0908550b4155d83')

package() {
  install -Dm755 "jscpd" "${pkgdir}/usr/bin/jscpd"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
