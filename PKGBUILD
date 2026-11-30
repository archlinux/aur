# Maintainer: bgh <aur at bgh dot io>

_pkgname=homer
pkgname="${_pkgname}-web"
pkgver=26.11.4
pkgrel=1
pkgdesc='A very simple static homepage for your server'
arch=('any')
url="https://github.com/homer-dashboard/${_pkgname}"
license=('Apache-2.0')
source=("${_pkgname}-${pkgver}.zip::${url}/releases/download/v${pkgver}/${_pkgname}.zip")
noextract=("${_pkgname}-${pkgver}.zip")
b2sums=('eb00790bc68672b11388d57a46eda0889d8608f289eab6b11f7fd68b16a35f16fcd4941d9b4e0fd47752f858fccea58e983c352dd14be6b3452ccc2f6a7cb8c8')

package() {
    local _dest_dir="/usr/share/webapps/${_pkgname}"

    install --directory "${pkgdir}${_dest_dir}"
    bsdtar --extract --file "${_pkgname}-${pkgver}.zip" --directory "${pkgdir}${_dest_dir}"
}
