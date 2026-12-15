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
sha256sums=('f703807e3e5f6629e6debd97fb4855e4379c12c3ecd62cbcb440769404f94e19')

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
