# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=spaceknife-bin
_pkgname=SpaceKnife
pkgver=0.3.8
pkgrel=1
pkgdesc="A modern cross-platform disk usage analyzer with a live treemap.现代化的跨平台硬盘占用分析工具，实时树图"
arch=(
	'aarch64'
	'x86_64'
)
url="https://spaceknife.kaltsit.dev"
_ghurl="https://github.com/DuskXi/SpaceKnife"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'gdk-pixbuf2'
	'webkit2gtk-4.1'
	'libayatana-indicator'
	'libappindicator'
)
makedepends=(
	'gendesk'
)
options=(
	'!emptydirs'
)
source=(
	"${pkgname%-bin}-${pkgver}.png::https://raw.githubusercontent.com/DuskXi/SpaceKnife/v${pkgver}/site/public/icon-512.png"
	"${pkgname%-bin}.sh"
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-arm64-tauri.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x64-tauri.tar.gz")
sha256sums=('fe565afa07a5cc5977f66594f3942f9019b19edcddd94f3984b00cd3dfd607bc'
            'ce404a41eba50acbb5f4907faea65314f909695b14e81e20aad4e5691dd79e8a')
sha256sums_aarch64=('2293561491a8157fe61d05ecdf36ff094819f1c7246ec790ff7f7c9ee1ddcdc5')
sha256sums_x86_64=('502daab3fa0d0fecbf6addfc315397e79420e20cdc9c3d273857e31b4830270c')
_get_app_dir() {
	find "${srcdir}" -type f -name "${pkgname%-bin}" -printf '%h\n' 2>/dev/null \
		| while read -r d; do [[ -d "${d}/resources" ]] && { echo "$d"; return 0; }; done
}
makedepends+=('imagemagick')
_generate_icons() {
	local _src="${srcdir}/${pkgname%-bin}-${pkgver}.png" _dir="${pkgdir}/usr/share/icons/hicolor"
	local _max; _max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	[[ $_src == *.svg ]] && install -Dm644 "$_src" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || break
		install -d "${_dir}/${_size}x${_size}/apps" && magick "$_src" -background none \
			-filter Lanczos -resize "${_size}x${_size}^" -gravity center -extent "${_size}x${_size}" \
			-strip -define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@pkgname@/${_pkgname}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	gendesk -q -f -n \
		--pkgname="${pkgname%-bin}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Utility" \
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
	install -Dm644 "${_app_dir}/licenses/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}