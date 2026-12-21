# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=phiola-bin
pkgver=2.17
pkgrel=1
pkgdesc="Fast audio player, recorder, converter."
arch=(
	'aarch64'
	'x86_64'
)
url="https://github.com/stsaz/phiola"
license=('BSD-2-Clause')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'jack'
	'libpulse'
	'alsa-lib'
)
makedepends=(
	'icoutils'
)
options=(
	'!strip'
)
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.tar.zst::${url}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-aarch64.tar.zst")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.tar.zst::${url}/releases/download/v${pkgver}/${pkgname%-bin}-${pkgver}-linux-x86_64.tar.zst")
sha256sums=('a86a5988cb40aac382d8734e79a64ea3a2b36bf498253ed2e58d1c0fbfe1c01f')
sha256sums_aarch64=('676798f0219bdbd6a229ca85da515f6724bc9571cd8df652f088100eb096c077')
sha256sums_x86_64=('35d03d1d76079565a0ed91e1504482ce2d2d4b92a2fccdd6697cffadbed97170')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/${pkgname%-bin}-2/mod/gui/${pkgname%-bin}.svg"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	for _size in 16 22 24 32 48 64 96 128 192 256; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "${_src}[0]" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	sed -i "s/^Icon=.*/Icon=${pkgname%-bin}/g" "${srcdir}/${pkgname%-bin}-2/mod/gui/${pkgname%-bin}.desktop"
	cp "${srcdir}/${pkgname%-bin}-2/${pkgname%-bin}-example.conf" "${srcdir}/${pkgname%-bin}-2/${pkgname%-bin}.conf"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${srcdir}/${pkgname%-bin}-2/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}-2/mod/gui/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/${pkgname%-bin}-2/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}