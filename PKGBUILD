# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=quickpdfjoin-bin
_pkgname='Quick PDF Join'
_appname=QuickPdfJoin
pkgver=1.2026.12.16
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
sha256sums_aarch64=('f4f3cffd1a6dc3e59730618cd597e56fd550f685b45f3d51951325dff958b774')
sha256sums_x86_64=('18bd52510ded7ee3e9aa67452c93ec5bddafdb72e1470861e84c83fbf3c5d70c')
_get_app_dir() {
	find "${srcdir}" -type f -name "${_appname}" -printf '%h\n' 2>/dev/null
}
makedepends+=('imagemagick')
_generate_icons() {
	_src="${_app_dir}/ApplicationIcon.ico"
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
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${_app_dir}/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${_app_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}