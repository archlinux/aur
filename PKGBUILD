# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgbase=ttf-tiny5-mono
pkgname=('ttf-tiny5-mono' 'ttf-tiny5-mono-extra')
pkgver=3.003
pkgrel=1
pkgdesc="Five-pixel monospace fonts with a programming ligature variant"
arch=('any')
url="https://github.com/Gissio/font_Tiny5Mono"
license=('OFL-1.1-no-RFN')
_commit=736d2147c4222f9d961dd62ae8f78e7bb3479419
source=("${pkgbase}-${_commit}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('0c4a14a43ccb5e2f34c12ac4575d597e2aaaf45ceb53e651c35de94194b4675f')

package_ttf-tiny5-mono() {
    cd "${srcdir}/font_Tiny5Mono-${_commit}"
    install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" fonts/ttf/Tiny5{Mono,Code}-{Regular,Bold,Italic,BoldItalic}.ttf
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" OFL.txt
}

package_ttf-tiny5-mono-extra() {
    pkgdesc="CRT, LCD and Matrix faces for Tiny5 Mono and Tiny5 Code"
    depends=('ttf-tiny5-mono')

    cd "${srcdir}/font_Tiny5Mono-${_commit}"
    install -Dm644 -t "${pkgdir}/usr/share/fonts/${pkgname}" fonts/ttf/Tiny5{Mono,Code}-{CRT,LCD,Matrix}*.ttf
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" OFL.txt
}
