# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=zen-stories
pkgver=1.1
pkgrel=1
pkgdesc="Display and search classic Zen teaching stories and parables"
arch=('any')
url="https://gitlab.com"
license=('MIT' 'LicenseRef-scancode-public-domain')
depends=('bash' 'fortune-mod' 'gawk' 'zenity')
source=("https://gitlab.com/bodhi.zazen/${pkgname}/-/archive/v${pkgver}/${pkgname}-v${pkgver}.tar.gz")
sha256sums=('2d78997a7cbfa96482b169fd768ac5b95bda780b7588d9161c2757a50f2ea2d5')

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
