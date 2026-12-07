# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=popcorn-fx-bin
_pkgname=popcorn-time
pkgver=0.10.2
pkgrel=1
pkgdesc="A multi-platform torrent streaming client that includes an integrated media player with support for embedded devices such as the Raspberry PI."
arch=(
	'aarch64'
	'x86_64'
)
url="https://github.com/yoep/popcorn-fx"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}" "${_pkgname}" "${_pkgname//_/ }")
depends=(
	'alsa-lib'
	'openssl-3'
	'libxtst'
	'libxrender'
	'dbus'
)
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_aarch64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_x86_64.deb")
sha256sums=('b1629de954e31decdfd5edc307557bd2f26374fe80e6dcf882425be2fb544931')
sha256sums_aarch64=('3e61b0fdf3b1575c9d6d72d40964a2998176000bfe642f2ca9c2a95fb805f23c')
sha256sums_x86_64=('2ab8bc424fa25cc4c058f06ace4f472b532dcd3c2c63a71696f12d8342688cc0')
_get_java_version() {
	local _v
	_v=$(find "${srcdir}/opt/${_pkgname}/main/runtimes" -mindepth 1 -maxdepth 1 -type d -printf '%f\n' 2>/dev/null)
	[[ -n ${_v} && ${_v} != *$'\n'* ]] || { echo "ERROR: cannot determine bundled java version" >&2; return 1; }
	printf '%s\n' "${_v}"
}
_generate_icons() {
	local _src="${srcdir}/opt/${_pkgname}/${_pkgname}.png" _s _max _last=0 _sizes=()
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
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${_pkgname}/g
		s/@appver@/${pkgver}/g
		s/@java_ver@/${_java_ver}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	sed -i -e "
		s/\/opt\/${_pkgname}\/${_pkgname}/${pkgname%-bin}/g
		s/\/opt\/${_pkgname}\/${_pkgname}.png/${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/${_pkgname}.desktop"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}/"
	cp -a "${srcdir}/opt/${_pkgname}/." "${pkgdir}/usr/lib/${pkgname%-bin}/"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
}