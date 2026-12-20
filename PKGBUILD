# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=zen-koan
pkgver=1.4
pkgrel=1
pkgdesc="Display and search Zen koans from The Gateless Gate"
arch=('any')
url="https://gitlab.com/bodhi.zazen/zen-koan"
license=('MIT' 'Unlicense')
depends=('bash' 'fortune-mod' 'gawk' 'grep' 'sed' 'python' 'tk')
optdepends=('zenity: alternative plain-text dialog frontend'
            'noto-fonts-cjk: CJK brush-serif rendering for 無門関 header')
source=("${pkgname}-${pkgver}.tar.gz::${url}/-/archive/v${pkgver}/${pkgname}-v${pkgver}.tar.gz")
sha256sums=('d851edcb63aed8c6a35c6f538a48bead6fb89fd627a9bba94b13b237aa85b000')

build() {
    cd "${srcdir}/${pkgname}-v${pkgver}"
    make PREFIX=/usr
}

package() {
    cd "${srcdir}/${pkgname}-v${pkgver}"
    make PREFIX=/usr DESTDIR="${pkgdir}" DATADIR="/usr/share/fortune" install
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 ATTRIBUTION.md "${pkgdir}/usr/share/doc/${pkgname}/ATTRIBUTION.md"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
