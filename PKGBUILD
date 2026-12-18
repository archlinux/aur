# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=woterm-bin
_pkgname=WoTerm
pkgver=10.9.2
_releasedate=202612172112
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
)
source=(
	#"${pkgname%-bin}-${pkgver}.tar.gz::https://down.woterm.com/linux/${pkgname%-bin}-linux-x86_64-portable-v${pkgver}-${_releasedate}.tar.gz"
	"${pkgname%-bin}-${pkgver}.tar.gz::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-${CARCH}-portable-v${pkgver}-${_releasedate}.tar.gz"
	"${pkgname%-bin}.sh"
)
sha256sums=('372c396c217ab48a66a2c47cea59c40d376eda058c493b2eeadfec3f44281ebd'
            '6a544c36499027c03082b996c4154798bcfd2238c89578f5003708463e1176c5')
_get_app_dir() {
	local _d _bindir
	while read -r _bindir; do
		_d="${_bindir%/bin}"
		[[ -d "${_d}/lib" && -d "${_d}/plugins" && -d "${_d}/qml" ]] && { printf '%s\n' "${_d}"; return 0; }
	done < <(find "${srcdir}" -type f -path "*/bin/${pkgname%-bin}" -perm -u+x -printf '%h\n' 2>/dev/null)
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="$(_get_app_dir)/${pkgname%-bin}.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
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
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${_app_dir}/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
}