# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgbase=ttf-dotmatrix
pkgname=('ttf-dotmatrix' 'ttf-dotmatrix-extra')
pkgver=2.000
pkgrel=2
pkgdesc="Standard-width dot-matrix fonts modeled on the Epson FX-80"
arch=('any')
url="https://github.com/Gissio/font_DotMatrix"
license=('OFL-1.1-no-RFN')
source=("${url}/releases/download/${pkgver}/DotMatrix-${pkgver}.zip")
sha256sums=('0b6c0ae4d3501a2e1d6526372f90364918a48cb359ebd7407b8038d6a5d9b44b')

package_ttf-dotmatrix() {
    install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" "${srcdir}"/ttf/DotMatrix{Mono,Code,Sans}-*.ttf
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${srcdir}/OFL.txt"
}

package_ttf-dotmatrix-extra() {
    pkgdesc="Alternate-width faces for DotMatrix Mono, Code and Sans"
    depends=('ttf-dotmatrix')

    install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" \
        "${srcdir}"/ttf/DotMatrix{Mono,Code,Sans}{Condensed,SemiExpanded,Expanded,ExtraExpanded,UltraExpanded}-*.ttf
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" "${srcdir}/OFL.txt"
}
