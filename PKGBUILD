# Maintainer: Dan Griffiths <me at evertiro dot com>

pkgname=caelestia-wallpaper-rotator
_pkgname=wallpaper-rotator
pkgver=1.0.0
pkgrel=1
pkgdesc='Simple wallpaper rotator for Caelestia'
arch=('any')
url='https://github.com/caelestia-community/wallpaper-rotator'
license=('GPL-3.0-only')
#depends=('caelestia-cli')
source=("${pkgname}-${pkgver}::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('e48183766431107ed0f3fbec152925b8064168d49ce3d6422001924b9873d4ce')

package() {
    cd "${_pkgname}-${pkgver}"

    install -dm755 "${pkgdir}/etc/systemd/user"
    install -m644 "service/caelestia-wallpaper-rotator.service" "${pkgdir}/etc/systemd/user"
    install -m644 "service/caelestia-wallpaper-rotator.timer" "${pkgdir}/etc/systemd/user"
}
