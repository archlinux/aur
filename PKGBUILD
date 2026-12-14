# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=zen-koan
pkgver=1.0
pkgrel=1
pkgdesc="Display and search Zen koans from The Gateless Gate"
arch=('any')
url="https://gitlab.com/bodhi.zazen/zen-koan"
license=('MIT')
depends=('bash' 'fortune-mod' 'grep' 'sed')
makedepends=('fortune-mod')
source=("https://gitlab.com/bodhi.zazen/zen-koan/-/raw/main/${pkgname}-${pkgver}.tar.xz")
sha256sums=('26216def1978b4edbb31f76c29f9dde815589e4a6f721cf6b7ca7c3e99ab9203')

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
