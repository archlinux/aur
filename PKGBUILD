# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=zen-stories
pkgver=1.3
pkgrel=1
pkgdesc="Display and search classic Zen teaching stories and parables"
arch=('any')
url="https://gitlab.com/bodhi.zazen/zen-stories"
license=('MIT' 'LicenseRef-scancode-public-domain')
depends=('bash' 'fortune-mod' 'gawk' 'python' 'tk')
optdepends=('zenity: alternative plain-text dialog frontend')
source=("${pkgname}-${pkgver}.tar.gz::${url}/-/archive/v${pkgver}/${pkgname}-v${pkgver}.tar.gz")
sha256sums=('f19bfa34433322a7cd1f3be3b0c3917c01b95174526b698604e3d89fe1eaf7f3')

build() {
  cd "${srcdir}/${pkgname}-v${pkgver}"
  make FORTUNE_DIR=/usr/share/fortune
}

package() {
  cd "${srcdir}/${pkgname}-v${pkgver}"
  make DESTDIR="${pkgdir}" PREFIX=/usr FORTUNE_DIR=/usr/share/fortune install
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 ATTRIBUTION.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-PUBLIC-DOMAIN"
  install -Dm644 ATTRIBUTION.md "${pkgdir}/usr/share/doc/${pkgname}/ATTRIBUTION.md"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
