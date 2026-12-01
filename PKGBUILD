# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=imagefanreloaded-avalonia-bin
_pkgname=ImageFanReloaded
pkgver=1.2026.12.01
pkgrel=1
pkgdesc="ImageFan Reloaded is a light-weight image viewer, supporting multi-core processing."
arch=(
	'aarch64'
	'x86_64'
)
url="https://github.com/mihnea-radulescu/imagefanreloaded"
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
	'imagemagick'
	'gendesk'
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${url}/releases/download/${pkgver}/${_pkgname}_Linux_arm64.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${url}/releases/download/${pkgver}/${_pkgname}_Linux_x64.tar.gz")
sha256sums_aarch64=('d2395609043d32a21f46f45e118e7a3118c96907df8844b75a13ad9a8dd067ee')
sha256sums_x86_64=('69a4048c1bee9e2652ba7b621d2d0b3f3eaefdf1bee384add03b49907ea3980f')
_get_app_dir() {
	find "${srcdir}" -maxdepth 1 -type d -name "${_pkgname}_Linux_*" -print 2>/dev/null | head -n1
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
	cd "${srcdir}"
	gendesk -q -f -n \
		--pkgname="${pkgname%-bin}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Graphics" \
		--name="${_pkgname}" \
		--exec="${pkgname%-bin} %U"
}
package() {
	install -Dm755 -d "${pkgdir}/usr/"{bin,lib/"${pkgname%-bin}"}
	cp -a "$(_get_app_dir)/." "${pkgdir}/usr/lib/${pkgname%-bin}/"
	ln -sf "/usr/lib/${pkgname%-bin}/${_pkgname}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "$(_get_app_dir)/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}