# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=xinghuo-note-bin
_debname=com.gitee.xinghuo.note
pkgver=3.0.6
_releasedata=20261125
pkgrel=1
pkgdesc="Note Master, a convenient note-taking tool for recording temporary information, reminders, or to-do tasks on the desktop. Beautiful interface, small size, and fast speed.(Prebuilt version)"
arch=('x86_64')
url="https://gitee.com/xinghuowangluo/note"
license=('MulanPSL-2.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'qt6-base'
	'hicolor-icon-theme'
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${_debname}_${pkgver}-${_releasedata}_amd64_Deepin25.deb"
	"LICENSE-${pkgver}::${url}/raw/v${pkgver}/LICENSE"
)
sha256sums=('cae0d7cb34b745b21e4b015749c1f88586f08255f536c49500bd5ba9844fcac5'
			'6326ae60dd78c85b1f2f6ff308ef1615ff939323270d838e8ebab20f5de1a8c5')
makedepends+=('imagemagick')
_generate_icons() {
	local _src _dir _max _size
	_src="${srcdir}/opt/apps/${_debname}/icon/note.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%[fx:min(w,h)]' "$_src") || return 1
	for _size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "$_src" -background none -filter Lanczos \
			-resize "${_size}x${_size}^" -gravity center \
			-extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 \
			"${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/Name=note/Name=Xinghuo Note/g
		s/\/opt\/apps\/${_debname}\/bin\/note/${pkgname%-bin}/g
		s/\/opt\/apps\/${_debname}\/icon\/note.png/${pkgname%-bin}/g
		s/Categories=Application/Categories=Utility;/g
	" "${srcdir}/usr/share/applications/note.desktop"
}
package() {
	install -Dm755 "${srcdir}/opt/apps/${_debname}/bin/note" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/note.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}