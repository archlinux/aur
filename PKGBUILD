# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=realesrgan
pkgname="${_appname}-gui-bin"
_pkgname="Real-ESRGAN GUI"
pkgver=0.2.5.0
_pkgver=autobuild_20240602_060617
pkgrel=4
pkgdesc="Cross-platform GUI for image upscaler Real-ESRGAN with additional features. Now with Real-CUGAN support!(Prebuilt version)"
arch=('x86_64')
url="http://akarin.dev/realesrgan-gui/"
_ghurl="https://github.com/TransparentLC/realesrgan-gui"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'vulkan-icd-loader'
	'zlib'
	'hicolor-icon-theme'
	'libgcc'
	'libgomp'
)
makedepends=(
	'gendesk'
)
options=(
	'!emptydirs'
)
source=(
	"${pkgname%-bin}-${pkgver}.tar.xz::${_ghurl}/releases/download/${_pkgver//_/-}/${pkgname%-bin}-ubuntu-bundled-v${pkgver}.tar.xz"
	"${pkgname%-bin}-${pkgver}.png::https://raw.githubusercontent.com/TransparentLC/realesrgan-gui/${_pkgver//_/-}/icon-1024px.png"
)
sha256sums=('faf3f876ec173ed98c4ba7a5724aad2efa0088fbb1608639503ff822d484ff33'
			'a989cff54510fcdd651a0e6d1818288ce7633cc6ba968adf6dd92bb21b813831')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/${pkgname%-bin}-${pkgver}.png"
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
		--categories="Graphics" \
		--name="${_pkgname}" \
		--exec="${pkgname%-bin}"
	touch "${srcdir}/${pkgname%-bin}/config.ini"
}
package() {
	install -Dm755 -d "${pkgdir}/usr/"{bin,lib}
	cp -a "${srcdir}/${pkgname%-bin}"  "${pkgdir}/usr/lib/"
	ln -sf "/usr/lib/${pkgname%-bin}/${pkgname%-bin}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	chmod 666 "${pkgdir}/usr/lib/${pkgname%-bin}/config.ini"
}