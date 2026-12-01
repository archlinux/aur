# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=netmount-bin
_pkgname=NetMount
pkgver=1.2.8
pkgrel=1
pkgdesc="Unified management and mounting of cloud storage facilities.统一管理和挂载云存储设施"
arch=(
	'aarch64'
	'x86_64'
)
url="http://netmount.cn/"
_ghurl="https://github.com/VirtualHotBar/NetMount"
license=('AGPL-3.0-or-later')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'webkit2gtk-4.1'
	'rclone'
	'openlist'
)
options=(
	'!strip'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
sha256sums_aarch64=('e547761210c9a0bf6e854000f639ed3fb241cffe178340c33f30aca3ef6dc166')
sha256sums_x86_64=('d1dfc4116cd67fa093c74288680d795d207a70ad7c5ed11b3b2314927514a8e3')
_generate_icons() {
	local _src="${srcdir}/usr/share/icons/hicolor/712x712/apps/${pkgname%-bin}.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	bsdtar -xf "${srcdir}/data."*
	ln -sf "/usr/bin/openlist" "${srcdir}/usr/lib/${_pkgname}/binaries/openlist-${CARCH}-unknown-linux-gnu"
	ln -sf "/usr/bin/rclone" "${srcdir}/usr/lib/${_pkgname}/binaries/rclone-${CARCH}-unknown-linux-gnu"
}
package() {
	install -Dm755 "${srcdir}/usr/bin/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
}