# Maintainer: Dan Griffiths <me at evertiro dot com>

pkgname=caelestia-wallpaper-rotator
_pkgname=wallpaper-rotator
pkgver=1.0.1
pkgrel=1
pkgdesc='Simple wallpaper rotator for Caelestia'
arch=('any')
url='https://github.com/caelestia-community/wallpaper-rotator'
license=('GPL-3.0-only')
#depends=('caelestia-cli')
source=("${pkgname}-${pkgver}::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('54feeb32e429c8f5d9c1ed6c436eb34d89e55593a72131ea69a9b6a9349ef9e9')

package() {
    cd "${_pkgname}-${pkgver}"

    install -dm755 "${pkgdir}/etc/systemd/user"
    install -m644 "service/caelestia-wallpaper-rotator.service" "${pkgdir}/etc/systemd/user"
    install -m644 "service/caelestia-wallpaper-rotator.timer" "${pkgdir}/etc/systemd/user"
}
