# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=quickpdfjoin-bin
_pkgname='Quick PDF Join'
_appname=QuickPdfJoin
pkgver=1.2026.12.11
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
)
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.gz::${url}/releases/download/${pkgver}/${_pkgname// /}_Linux_arm64.tar.gz")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.gz::${url}/releases/download/${pkgver}/${_pkgname// /}_Linux_x64.tar.gz")
source=("${pkgname%-bin}.sh")
sha256sums=('088a945383def01b8512d96ce68cc3c2035e64056c5539302be36e6f730290bd')
sha256sums_aarch64=('75f49a93e5c138cad1f33c5ec594efbfbd5c8aa4119a7e070d8d671593819ff3')
sha256sums_x86_64=('d7854288c9ec717f6e87df5b52afb6f33392ddad77b0b90b555e365a9141c056')
_get_app_dir() {
	find "${srcdir}" -type f -name "${_appname}" -printf '%h\n' 2>/dev/null
}
makedepends+=('imagemagick')
_generate_icons() {
	local _src="$(_get_app_dir)/ApplicationIcon.ico" _max _size
	local _dir="${pkgdir}/usr/share/icons/hicolor"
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