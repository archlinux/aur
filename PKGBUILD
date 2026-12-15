# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=zen-koan
pkgver=1.1
pkgrel=1
pkgdesc="Display and search Zen koans from The Gateless Gate"
arch=('any')
url="https://gitlab.com/bodhi.zazen/zen-koan"
license=('MIT' 'LicenseRef-Public-Domain')
depends=('bash' 'fortune-mod' 'gawk' 'grep' 'sed')
makedepends=('fortune-mod')
source=("https://gitlab.com/bodhi.zazen/zen-koan/-/raw/main/${pkgname}-${pkgver}.tar.xz")
sha256sums=('e9e907194fd4c57402df92526888a2eaaea95285f91173d6d915daaa31d20bde')

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    make PREFIX=/usr
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    make PREFIX=/usr DESTDIR="${pkgdir}" DATADIR="/usr/share/fortune" install
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 ATTRIBUTION.md "${pkgdir}/usr/share/doc/${pkgname}/ATTRIBUTION.md"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
