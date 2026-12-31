# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=mootool-next-fx-bin
_pkgname="MooTool Next FX"
pkgver=1.0.1
pkgrel=1
pkgdesc="Handy tool set for developers."
arch=('x86_64')
url="https://mootool.luoboduner.com/"
_ghurl="https://github.com/rememberber/MooTool"
license=('MIT')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'alsa-lib'
	'libx11'
	'libxrender'
	'libxtst'
	'hicolor-icon-theme'
	'libxext'
	'libxi'
)
makedepends=(
	'gendesk'
)
options=(
	'!strip'
)
source=(
	"${pkgname%-bin}-${pkgver}.tar.gz::${_ghurl}/releases/download/next-fx-v${pkgver}/${_pkgname// /-}-${pkgver}-linux-x64.tar.gz"
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/rememberber/MooTool/next-fx-v${pkgver}/LICENSE.txt"
)
sha256sums=('127f3ebe9cfef2cdbb96a20b1ddb589a9a4128e729053b241e20d068cc86018b'
            '91930d61ff6e2bd3ceaf0ac0de4431d4ede9a9a940ca327367820df54762e333')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/${_pkgname}/lib/${_pkgname}.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 22 24 32 48 64 96 128 192 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "${_src}[0]" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	gendesk -q -f -n \
		--pkgname="${pkgname%-bin}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Development" \
		--name="${_pkgname}" \
		--exec="${pkgname%-bin} %U"
}
package() {
	install -Dm755 -d "${pkgdir}/usr/"{bin,lib/"${pkgname%-bin}"}
	cp -a "${srcdir}/${_pkgname}/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	ln -sf "/usr/lib/${pkgname%-bin}/bin/${_pkgname}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}