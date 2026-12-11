# Maintainer: otaj

pkgname=plymouth-theme-hexagon-alt-gruvbox
pkgver=0.0.5
pkgrel=1
pkgdesc="Gruvbox recolorization of one of the hexagon plymouth themes"
arch=('any')
url="https://github.com/otaj/plymouth-theme-hexagon-alt-gruvbox"
license=('GPL')
depends=('plymouth')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.zip::${url}/archive/refs/tags/${pkgver}.zip")
sha256sums=('00322d55536a1f5db62cf3ab92fa0250b61ea85c548185bf2cc4304d7b8f744a')

package() {
    cd "${srcdir}/${pkgname}-${pkgver}/hexagon-alt-gruvbox"
    mkdir -p "${pkgdir}/usr/share/plymouth/themes/hexagon-alt-gruvbox"
    find . -type f -exec install -Dm644 "{}" "${pkgdir}"/usr/share/plymouth/themes/hexagon-alt-gruvbox/ \;
}
