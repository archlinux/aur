# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgbase=ttf-tiny5
pkgname=('ttf-tiny5' 'ttf-tiny5-extra')
pkgver=2.007
pkgrel=1
pkgdesc="Five-pixel fonts in proportional Tiny5 and heavier Tiny5 Duo styles"
arch=('any')
url="https://github.com/Gissio/font_Tiny5"
license=('OFL-1.1-no-RFN')
source=("${pkgbase}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('0627355362edc791b252f2b7f87fb71e1d80d13ec71649117dd9a3c24b3b9717')

package_ttf-tiny5() {
    cd "${srcdir}/font_Tiny5-${pkgver}"
    install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" fonts/ttf/{Tiny5,Tiny5Duo}-{Regular,Bold,Italic,BoldItalic}.ttf
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" OFL.txt
}

package_ttf-tiny5-extra() {
    pkgdesc="CRT, LCD and Matrix faces for Tiny5 and Tiny5 Duo"
    depends=('ttf-tiny5')

    cd "${srcdir}/font_Tiny5-${pkgver}"
    install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" fonts/ttf/{Tiny5,Tiny5Duo}-{CRT,LCD,Matrix}*.ttf
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" OFL.txt
}
