# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=slashdocs-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="Let AI agents publish reviewable HTML documents"
arch=('x86_64' 'aarch64')
url="https://github.com/razorpay/slashdocs"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/slashdocs_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/slashdocs_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('8c631c35c2324e168346ce72b32d9b78ba4a1b6b44554d7c1e67b0d689f90db4')
sha256sums_aarch64=('07246b1105fd021c4437e792c00858aff5cbcba511706742375a4acc73df0462')

package() {
  install -Dm755 "slashdocs" "${pkgdir}/usr/bin/slashdocs"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
