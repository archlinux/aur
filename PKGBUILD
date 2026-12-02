# Maintainer: dimflix <dimflix.official@gmail.com>
pkgname=rawline-bin
pkgver=1.2.2
pkgrel=1
pkgdesc="Cross-platform GUI proxy utility (binary release)"
arch=('x86_64')
url="https://github.com/ttrroyy/Rawline"
license=('GPL3')
provides=('rawline')
conflicts=('qthrone' 'qthrone-bin')
replaces=('qthrone-bin')
options=('!strip' '!debug')
source=("https://github.com/ttrroyy/Rawline/releases/download/rawline-${pkgver}/Rawline-${pkgver}-arch-x86_64.pkg.tar.zst")
sha256sums=('44f1281e143815d567bd1c645a883e0b634fd00889b2a06c00612d581f2f6444')

package() {
    cp -a "${srcdir}"/* "${pkgdir}/"
    rm -f "${pkgdir}/.BUILDINFO" "${pkgdir}/.MTREE" "${pkgdir}/.PKGINFO" "${pkgdir}/.INSTALL"
}
