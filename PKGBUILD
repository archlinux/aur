# Maintainer: darkmagicsauce <caitlyn dot williams at proton dot me>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

_pkgname=parkland
pkgname=${_pkgname}-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Flatseal + Warehouse + FlatPark's own features: Flatpak permissions and apps, in one place"
arch=('x86_64' 'aarch64')
url="https://github.com/flatpark/parkland"
license=('MIT')
depends=('hicolor-icon-theme' 'flatpak')
conflicts=($_pkgname)
provides=("${_pkgname}=${pkgver}")

source=("${url}/raw/refs/tags/v${pkgver}/LICENSE"
		"${url}/raw/refs/tags/v${pkgver}/packaging/flatpak/org.flatpark.Parkland.desktop"
		"${url}/raw/refs/tags/v${pkgver}/packaging/flatpak/org.flatpark.Parkland.svg")

sha256sums=('5f573f55fca363d825b4dea06e75710d51a3dc6ca0237ecc2982ceb11b8db972'
			'c831c1a4f8295c51dcb8dea0717910593d00a8478fe2b4a3aeceab07cfba93ab'
			'c643ff86908eaf513e288375a4e55c61ebf0413f603b65ddddbc14fda0d71660')

source_x86_64=("${_pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/org.flatpark.Parkland-x86_64")
source_aarch64=("${_pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/org.flatpark.Parkland-aarch64")

sha256sums_x86_64=('056166b61dd0132d609b033b93ca9f9b0760661e26c84a90f73c116418ce86cd')
sha256sums_aarch64=('f3d3e94d5d7182918df91d1311cbb55117b3e68e9acdabfa5da4906ea0948e31')

prepare() {
	sed -i 's/Exec=org.flatpark.Parkland/Exec=parkland/' "${srcdir}/org.flatpark.Parkland.desktop"
}

package() {
	install -vDm755 "${srcdir}/${_pkgname}-${pkgver}" "${pkgdir}/usr/bin/${_pkgname}"
	install -vDm644 "${srcdir}/org.flatpark.Parkland.desktop" -t "${pkgdir}/usr/share/applications/"
	install -vDm644 "${srcdir}/org.flatpark.Parkland.svg" -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"
	install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
