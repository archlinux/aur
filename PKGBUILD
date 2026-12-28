# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=3code-bin
pkgver=0.9.4
pkgrel=1
pkgdesc="Economical coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/capocasa/3code"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/3code-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/3code-linux-arm64.tar.gz")
sha256sums_x86_64=('b024809c496a0f59d6fa30a344cfea19e04319e1d02c239ec3fcf70820e4446c')
sha256sums_aarch64=('e73beade01867e7949842affe569bd23e02b9850eee63e178931f53241324923')

package() {
  install -Dm755 "3code" "${pkgdir}/usr/bin/3code"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
