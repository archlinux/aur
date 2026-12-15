# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=zen-stories
pkgver=1.0
pkgrel=1
pkgdesc="Display and search classic Zen teaching stories and parables"
arch=('any')
url="https://gitlab.com/bodhi.zazen/zen-stories"
license=('MIT' 'LicenseRef-scancode-public-domain')
depends=('bash' 'fortune-mod' 'gawk')
source=("https://gitlab.com/bodhi.zazen/zen-stories/-/raw/main/${pkgname}-${pkgver}.tar.xz")
sha256sums=('14afd53db4b54199b3e5a7310057c05cd98ad5ee7765b93e3b8ad9ac6b041ce7')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make FORTUNE_DIR=/usr/share/fortune
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  make DESTDIR="${pkgdir}" PREFIX=/usr FORTUNE_DIR=/usr/share/fortune install
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 ATTRIBUTION.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-PUBLIC-DOMAIN"
  install -Dm644 ATTRIBUTION.md "${pkgdir}/usr/share/doc/${pkgname}/ATTRIBUTION.md"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
