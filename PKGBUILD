# Maintainer: Nathan Chere <aur@nathanchere.com.au>
pkgname=ttf-piczel
pkgver=1.001
pkgrel=1
pkgdesc="Multilingual pixel font"
arch=('any')
url="https://codeberg.org/SpeedyOrc-C/Piczel-Font"
license=('LicenseRef-No-License-Stated')
source=("Piczel-${pkgver}-Regular.ttf::${url}/releases/download/${pkgver}/Piczel-Regular.ttf")
sha256sums=('7360bbbaebb2c21203bb86e21b1916e67c369b0da173b8c538d5f139f03143b1')

package() {
    install -Dm644 "${srcdir}/Piczel-${pkgver}-Regular.ttf" "${pkgdir}/usr/share/fonts/${pkgname}/Piczel-Regular.ttf"
}
