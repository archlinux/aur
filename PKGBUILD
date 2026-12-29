# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=scribobulate-bin
_pkgname=Scribobulate
_debname="com.extollit.${pkgname%-bin}"
pkgver=1.3.4
pkgrel=1
pkgdesc="Lightweight native GTK4/Rust Markdown editor with annotation support."
arch=('x86_64')
url="https://github.com/madmartian/scribobulate"
license=('Apache-2.0')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'glibc'
	'hicolor-icon-theme'
	'libgcc'
	'gtk4'
	'gdk-pixbuf2'
	'libx11'
	'graphene'
	'gtksourceview5'
)
options=(
	'!strip'
)
source=("${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_amd64.deb")
sha256sums=('41b3500e460601f59601a6c139473482e7866a1cd180ac469e9ba56d492b36ba')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/share/icons/hicolor/scalable/apps/${_debname}.svg"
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
	sed -i "s/^Icon=.*/Icon=${pkgname%-bin}/g" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
}
package() {
	install -Dm755 "${srcdir}/usr/bin/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	cp -a "${srcdir}/usr/share/${pkgname%-bin}" "${pkgdir}/usr/share/"
	install -Dm644 "${srcdir}/usr/share/doc/${pkgname%-bin}/"* -t "${pkgdir}/usr/share/doc/${pkgname%-bin}"
	install -Dm644 "${srcdir}/usr/share/man/man1/${pkgname%-bin}.1.gz" -t "${pkgdir}/usr/share/man/man1"
	install -Dm644 "${srcdir}/usr/share/man/man5/${pkgname%-bin}.5.gz" -t "${pkgdir}/usr/share/man/man5"
}