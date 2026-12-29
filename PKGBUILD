# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=nomo-bin
_pkgname=Nomo
_debname="com.${pkgname%-bin}.desktop"
pkgver=0.8.3
pkgrel=1
pkgdesc="A free, open-source, high-performance Markdown editor. Rewritten in Rust, our Markdown layout and rendering engine delivers a familiar WYSIWYG experience for Typora users and faster rendering for long documents."
arch=('x86_64')
url="https://github.com/nomo-md/nomo"
license=('AGPL-3.0-or-later')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'glibc'
	'hicolor-icon-theme'
	'libgcc'
	'libxkbcommon-x11'
	'libxkbcommon'
	'libxcb'
)
options=(
	'!strip'
)
source=("${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
sha256sums=('f3194f70beea948db77df6dc1d61aa4d48a902f33eacc13e79f8bd1d8d8d2cee')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/share/icons/hicolor/256x256/apps/${pkgname%-bin}.png"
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
	bsdtar -xf "${srcdir}/data."*
	sed -i "/^Categories=/a Keywords=${_debname};" "${srcdir}/usr/share/applications/${_debname}.desktop"
}
package() {
	install -Dm755 "${srcdir}/usr/bin/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	cp -a "${srcdir}/usr/share/${pkgname%-bin}" "${pkgdir}/usr/share/"
}