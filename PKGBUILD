# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=go-music-dl-bin
_pkgname="Go Music DL"
_rpmname=music-dl-desktop-go
pkgver=1.1.10
pkgrel=1
pkgdesc="一个基于 Go 语言的全网音乐搜索与下载工具。支持 CLI 命令行与 Web 服务双模式，内置网易云、QQ、酷狗、Bilibili、汽水音乐等 10+ 个主流平台，支持多源并发搜索与无损音质解析."
arch=('x86_64')
url="https://music.zkkp.nyc.mn/"
_ghurl="https://github.com/guohuiyuan/go-music-dl"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'webkit2gtk-4.1'
	'ffmpeg'
)
source=("${pkgname%-bin}-${pkgver}.deb::${_ghurl}/releases/download/v${pkgver}/${_rpmname}-linux-amd64.deb")
sha256sums=('74f91de2a6423988c17c0fc23cff4e86ff3ac2cbfc16387f3f6656a5670f62e0')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/share/icons/hicolor/256x256/apps/${_rpmname}.png"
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
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/^Name=.*/Name=${_pkgname}/g
		s/^Exec=.*/Exec=${pkgname%-bin}/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/${_rpmname}.desktop"
}
package() {
	install -Dm755 "${srcdir}/usr/bin/${_rpmname}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_rpmname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
}