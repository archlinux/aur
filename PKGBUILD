# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=zen-koan
pkgver=1.2
pkgrel=1
pkgdesc="Display and search Zen koans from The Gateless Gate"
arch=('any')
url="https://gitlab.com"
license=('MIT' 'Unlicense')
depends=('bash' 'fortune-mod' 'gawk' 'grep' 'sed' 'zenity')
source=("https://gitlab.com/bodhi.zazen/${pkgname}/-/archive/v${pkgver}/${pkgname}-v${pkgver}.tar.gz")
sha256sums=('3deafa647741a40be37f22702b81ade54b5eebe3415266ce761c7d93206d1f44')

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
