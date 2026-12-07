# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=quickpdfjoin-bin
_pkgname='Quick PDF Join'
_appname=QuickPdfJoin
pkgver=1.2026.12.07
pkgrel=1
pkgdesc="Quick PDF Join is a cross-platform application that joins multiple PDF files together."
arch=(
	'aarch64'
	'x86_64'
)
url="https://github.com/mihnea-radulescu/quickpdfjoin"
license=(
	"GPL-3.0-only"
	"MIT"
)
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
options=(
	'!strip'
	'staticlibs'
)
depends=(
	'fontconfig'
	'dotnet-runtime>=10'
	'hicolor-icon-theme'
)
makedepends=(
	'gendesk'
	'imagemagick'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${url}/releases/download/${pkgver}/${_pkgname// /}_Linux_arm64.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${url}/releases/download/${pkgver}/${_pkgname// /}_Linux_x64.tar.gz")
source=("${pkgname%-bin}.sh")
sha256sums=('088a945383def01b8512d96ce68cc3c2035e64056c5539302be36e6f730290bd')
sha256sums_aarch64=('3216c46e9e7db55c2b3a658201809696cbd060252989bf5722ad55459364c03b')
sha256sums_x86_64=('742faf60a46293aa56d826369c2568ebf2eb83911143e00ad2b900cd5cc46002')
_get_app_dir() {
	find "${srcdir}" -type f -name "${_appname}" -printf '%h\n' 2>/dev/null
}
_generate_icons() {
	local _src="$(_get_app_dir)/ApplicationIcon.ico" _s _max _last=0 _sizes=()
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
		s/@runname@/${_appname}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	gendesk -q -f -n \
	--pkgname="${pkgname%-bin}" \
	--pkgdesc="${pkgdesc}" \
	--categories="Utility" \
	--name="${_pkgname}" \
	--exec="${pkgname%-bin} %U"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "$(_get_app_dir)/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_app_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}