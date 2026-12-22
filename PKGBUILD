# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=ratssearch
pkgname="${_appname//ss/s-s}-bin"
_pkgname=RatsSearch
pkgver=2.3.8
pkgrel=1
pkgdesc="BitTorrent P2P multi-platform search engine for Desktop and Web servers with integrated torrent client."
arch=('x86_64')
url="https://github.com/librats/rats-search"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'libx11'
	'libglvnd'
	'hicolor-icon-theme'
	'qt6-base'
	'qt6-websockets'
	'qt6-svg'
	'xcb-util-keysyms'
	'xcb-util'
	'openssl-3'
	'libxkbcommon'
	'libxkbcommon-x11'
	'xcb-util-wm'
	'xcb-util-renderutil'
	'xcb-util-cursor'
	'xcb-util-image'
	'pcre2'
)
makedepends=(
	'imagemagick'
)
source=(
	"${pkgname%-bin}-${pkgver}-x86_64.AppImage::${url}/releases/download/v${pkgver}/${_pkgname}-Linux-x64-v${pkgver}.AppImage"
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/librats/rats-search/v${pkgver}/LICENSE"
	"${pkgname%-bin}.sh"
)
sha256sums=('c65d2459adef5145fc462740f69c2455c2c10d74bf66e792bfebce85e4e85cc9'
            'fa6a25af037d88ee811669579da9674e5694611599600b11e691115054f6fe2f'
            '11bcb7be9276fdd5bf485e04d3fc589c1dbc6a08c1812451cc93f804ae606645')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/squashfs-root/usr/share/icons/hicolor/512x512/apps/${_appname}.png"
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
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${_pkgname}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	rm -rf "${srcdir}/squashfs-root"
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	"${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage" --appimage-extract > /dev/null
	sed -i -e "
		s/Exec=${_pkgname}/Exec=${pkgname%-bin}/g
		s/Icon=${_appname}/Icon=${pkgname%-bin}/g
	" "${srcdir}/squashfs-root/usr/share/applications/${_appname}.desktop"
	find "${srcdir}/squashfs-root" -type d -exec chmod 755 {} +
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${srcdir}/squashfs-root/usr/bin" "${pkgdir}/usr/lib/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}/lib"
	for _lib in "${srcdir}/squashfs-root/usr/lib/"*.so.*; do
		_libname="$(basename "${_lib}")"
		if [ ! -f "/usr/lib/${_libname}" ]; then
			install -Dm755 "${_lib}" "${pkgdir}/usr/lib/${pkgname%-bin}/lib/${_libname}"
		fi
	done
	cp -a "${srcdir}/squashfs-root/usr/plugins" "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${srcdir}/squashfs-root/usr/translations" "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/squashfs-root/usr/share/applications/${_appname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}