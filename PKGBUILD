# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=gmark-bin
_pkgname=Gmark
_debname="com.kongweiguang.${pkgname%-bin}"
pkgver=0.2.31
pkgrel=1
pkgdesc="Local-first desktop workbench built with Rust & GPUI for Markdown, Typst, fast code viewing & zero-LSP navigation, JSON/JSONL, CSV/TSV, SVG, and PDF. | 基于 Rust + GPUI 的本地优先桌面工作台，支持 Markdown、Typst、代码阅读与零 LSP 导航、JSON/JSONL、CSV/TSV、SVG 与 PDF。"
arch=('x86_64')
url="https://github.com/kongweiguang/Gmark"
license=('GPL-3.0-or-later')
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
source=("${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${pkgname%-bin}-v${pkgver}-linux-x86_64.deb")
sha256sums=('ab220dc9b112abc448649affcac4f0836b35ffcc826724c8c719a75bd08ad994')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/share/icons/hicolor/512x512/apps/${_debname}.png"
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
	sed -i -e "
		s/^Icon=.*/Icon=${pkgname%-bin}/g
		/^Icon=/a Keywords=${_debname};
	" "${srcdir}/usr/share/applications/${_debname}.desktop"
}
package() {
	install -Dm755 "${srcdir}/usr/bin/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
}