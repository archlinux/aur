# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=mte-bin
_pkgname=MTE
pkgver=0.1.8
pkgrel=1
pkgdesc="A lightweight, cross-platform native text editor built with Go, featuring Git integration and a built-in terminal. 一款基于 Go 构建的轻量级跨平台原生文本编辑器，集成 Git 和终端。"
arch=('x86_64')
url="https://mte.imalun.com"
_ghurl="https://github.com/Open-Mte/Mte"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'hicolor-icon-theme'
	'glibc'
)
source=("${pkgname%-bin}-${pkgver}.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_amd64.deb")
sha256sums=('71f15bd2a6ed376fba7d5ebd34205d1de584f76eb34384df532230146e72f6f4')
makedepends+=('imagemagick')
_generate_icons() {
	local _src="${srcdir}/usr/share/icons/hicolor/512x512/apps/${pkgname%-bin}.png" _dir="${pkgdir}/usr/share/icons/hicolor"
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
	bsdtar -xf "${srcdir}/data."*
	sed -i "s/^Exec=.*/Exec=${pkgname%-bin} %U/g" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
}
package() {
	install -Dm755 "${srcdir}/opt/${pkgname%-bin}/${pkgname%-bin}" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	install -Dm644 "${srcdir}/opt/${pkgname%-bin}/libghostty-vt.so" -t "${pkgdir}/usr/lib/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/bin"
	ln -sf "/usr/lib/${pkgname%-bin}/${pkgname%-bin}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
}