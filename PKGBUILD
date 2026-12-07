# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=woterm-bin
_pkgname=WoTerm
pkgver=10.9.1
_releasedate=202612060830
pkgrel=1
pkgdesc="Easy to Use / Practical / Powerful / Modern (Prebuilt version)一款易用、实用、强大、现代的跨平台终端"
arch=('x86_64')
url="http://woterm.com/"
_ghurl="https://github.com/aoyiduo/woterm"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
options=("!strip")
depends=(
	'qt6-5compat'
	'qt6-virtualkeyboard'
	'qt6-quicktimeline'
	'qt6-serialport'
	'qt6-scxml'
	'gtk3'
	'qt6-charts'
	'qt6-declarative'
	'libssh'
)
makedepends=(
	'gendesk'
	'imagemagick'
)
source=(
	#"${pkgname%-bin}-${pkgver}.tar.gz::https://down.woterm.com/linux/${pkgname%-bin}-linux-x86_64-portable-v${pkgver}-${_releasedate}.tar.gz"
	"${pkgname%-bin}-${pkgver}.tar.gz::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-${CARCH}-portable-v${pkgver}-${_releasedate}.tar.gz"
	"${pkgname%-bin}.sh"
)
sha256sums=('e1bd297c636206763c880e39ecf565d6e58fa0b253f98f4b49baecea9eb86c68'
            '6a544c36499027c03082b996c4154798bcfd2238c89578f5003708463e1176c5')
_get_app_dir() {
	local _d _bindir
	while read -r _bindir; do
		_d="${_bindir%/bin}"
		[[ -d "${_d}/lib" && -d "${_d}/plugins" && -d "${_d}/qml" ]] && { printf '%s\n' "${_d}"; return 0; }
	done < <(find "${srcdir}" -type f -path "*/bin/${pkgname%-bin}" -perm -u+x -printf '%h\n' 2>/dev/null)
}
_generate_icons() {
	local _src="$(_get_app_dir)/${pkgname%-bin}.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	gendesk -q -f -n \
		--pkgname="${pkgname%-bin}" \
		--pkgdesc="${pkgdesc}" \
		--categories="System;Utility" \
		--name="${_pkgname}" \
		--exec="${pkgname%-bin} %U"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "$(_get_app_dir)/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
}