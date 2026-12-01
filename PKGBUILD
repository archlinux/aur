# Maintainer: don-gik <dongigdong@gmail.com>
pkgname=openmeters-bin
_pkgname=openmeters
pkgver=1.19.0
pkgrel=1
pkgdesc="OpenMeters binary release"
arch=('x86_64')
url="https://github.com/httpsworldview/openmeters"
license=('GPL-3.0-or-later')
groups=()
depends=('pipewire')
provides=("$_pkgname")
conflicts=("$_pkgname")

source=("${_pkgname}-${pkgver}.tar.xz::https://github.com/httpsworldview/openmeters/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64-linux-gnu.tar.xz")
sha256sums=('eb78c5d18b5dec4d8db0a5363dbce8df77602962b34dd87ff95024f2d6670681')

package() {
    local _dir="${srcdir}/${_pkgname}-${pkgver}-x86_64-linux-gnu"
    install -Dm755 "${_dir}/bin/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    cp -a "${_dir}/share" "${pkgdir}/usr/"
}
