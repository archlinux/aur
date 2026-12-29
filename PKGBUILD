# Maintainer: don-gik <dongigdong@gmail.com>
pkgname=openmeters-bin
_pkgname=openmeters
pkgver=1.21.1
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
sha256sums=('77add5bb25b5d8a1557c764ccd94249d09bf9d12c7903815e9829d632c4ae46d')

package() {
    local _dir="${srcdir}/${_pkgname}-${pkgver}-x86_64-linux-gnu"
    install -Dm755 "${_dir}/bin/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
    cp -a "${_dir}/share" "${pkgdir}/usr/"
}
