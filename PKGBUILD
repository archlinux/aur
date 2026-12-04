# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rsstig-bin
pkgver=0.2.3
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
sha256sums_x86_64=('e9cf4e0bff2862c9e0d6638baf650c25940f62ce9af8e762a41a9cbc62c8f6ef')
sha256sums_aarch64=('4df16a131988d64e89dcab8ebd7124d1c5c394871f3da16f59545b61db49f333')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/rsstig"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
