# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rsstig-bin
pkgver=0.2.4
pkgrel=1
pkgdesc="An unconventional terminal RSS/Atom reader"
arch=('x86_64' 'aarch64')
url="https://github.com/indium114/rsstig"
license=('Unlicense')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/indium114/rsstig/${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/rsstig_Linux_x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/rsstig_Linux_arm64")
sha256sums=('6b0382b16279f26ff69014300541967a356a666eb0b91b422f6862f6b7dad17e')
sha256sums_x86_64=('5b20ccaa649ef9bbfcf320e956d2f8db303e5dfe904c831723df62c331a8abcd')
sha256sums_aarch64=('86f7da498c94dd7b92633bbe09c4823c1f88aaf4b88d7ac76bad481215834388')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rsstig"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
