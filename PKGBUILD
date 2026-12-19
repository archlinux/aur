# Maintainer: Pavel Dobiáš <git at paveldobias dot eu>

pkgname=imageglass-bin
pkgver=10.1.0.1221
pkgrel=1
pkgdesc="A Fast, Seamless Photo Viewer"
arch=(x86_64)
url="https://imageglass.org"
license=("GPL-3.0-only")
depends=(
    "fontconfig"
    "glibc"
    "hicolor-icon-theme"
    "libgomp"
)
provides=("imageglass")
conflicts=("imageglass")
options=(!debug)
source=(
    "https://github.com/d2phap/ImageGlass/releases/download/${pkgver}/ImageGlass_${pkgver}_linux-x64.tar.gz"
    "imageglass.desktop"
    "https://raw.githubusercontent.com/d2phap/ImageGlass/75a296287f338edcf409eee3917531b25ff5d927/source/__assets/logo_c_512.png"
)
sha256sums=(
    "8ae88b640ed4d3fe1bb77a2a68f2b076319d00c4685b0d387d163260634776de"
    "c470aeb84bcd7b41b9c33404febaa7401903555b7d77d3edebf68084771f3926"
    "951b6825a2e9e460cf85430a92336647481ecc87e2151c9d7d8940612107bbca"
)

package() {
    install -d "${pkgdir}/opt/imageglass"
    cp -a ImageGlass/. "${pkgdir}/opt/imageglass/"

    install -Dm644 ImageGlass/_themes/Kobe/logo.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/imageglass.svg"
    install -Dm644 logo_c_512.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/imageglass.png"
    install -Dm644 imageglass.desktop "${pkgdir}/usr/share/applications/imageglass.desktop"

    install -d "${pkgdir}/usr/bin"
    ln -s "/opt/imageglass/ImageGlass" "${pkgdir}/usr/bin/imageglass"

}
