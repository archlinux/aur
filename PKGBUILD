# Maintainer: Sohrab Behdani <behdanisohrab@gmail.com>

pkgname=arman-vpn-client-bin
_pkgname=arman-vpn-client
pkgver=1.0.24
pkgrel=1
pkgdesc="Unofficial desktop client for a free VPN through Mozilla's servers"
arch=('x86_64')
url="https://github.com/armanlife/${_pkgname}"
license=('GPL-3.0-only')
depends=('gtk3' 'hicolor-icon-theme' 'polkit')
optdepends=('libayatana-appindicator: system tray icon support')
provides=("arman-vpn=${pkgver}")
conflicts=('arman-vpn')
options=(!strip)
noextract=("${pkgname}-${pkgver}.deb")
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.deb::${url}/releases/download/v${pkgver}/Arman-VPN-Linux-amd64.deb")
sha256sums=('adaba1545ad992f9bcbe9b7adaa1b4468609bd0170c09187e9ed6f9a40f111d4')

package() {
	local _deb="${srcdir}/${pkgname}-${pkgver}.deb"

	# Extract the Debian data archive; the maintainer scripts are replaced by
	# the pacman install scriptlet below.
	bsdtar -xf "${_deb}" -C "${srcdir}"
	bsdtar -xf "${srcdir}"/data.tar.* -C "${pkgdir}" --no-same-owner
}
