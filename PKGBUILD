# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=ratssearch
pkgname="${_appname//ss/s-s}-bin"
_pkgname=RatsSearch
pkgver=2.3.7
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
source=(
	"${pkgname%-bin}-${pkgver}-x86_64.AppImage::${url}/releases/download/v${pkgver}/${_pkgname}-Linux-x64-v${pkgver}.AppImage"
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/librats/rats-search/v${pkgver}/LICENSE"
	"${pkgname%-bin}.sh"
)
sha256sums=('1efe7f80d908af28799c1367395e7f809b1d65a32002b3462b31373bc2563aa5'
			'fa6a25af037d88ee811669579da9674e5694611599600b11e691115054f6fe2f'
			'216b754c5be3b7d33ebc915743a3bc4d6663a63b0a07468c88cc26bf20908cb4')
_install_icons() {
	local _s="${1:-$srcdir}" _n="${pkgname%-bin}" _i _e _z
	while IFS= read -r -d '' _i; do
		_e=${_i##*.}
		_z=$(printf %s "${_i%/*}"|grep -oE '[0-9]+x[0-9]+(@[0-9]+x?)?|scalable'|tail -n1)
		[[ $_z ]] || _z=$([[ $_e == svg ]]&&echo scalable||od -An -tx1 -j16 -N8 "$_i"| \
		{ read a b c d e f g h; printf %dx%d 0x$a$b$c$d 0x$e$f$g$h; })
		[[ $_z =~ ^[0-9]+x[0-9]+(@[0-9]+x?)?$ || $_z == scalable ]]||_z=scalable
		install -Dm644 "$_i" "$pkgdir/usr/share/icons/hicolor/$_z/apps/$_n.$_e"
	done < <(find "$_s" \( -path '*/share/icons/*' -o -path '*/share/pixmaps/*' \
		-o -path '*entries/icons/*' \) -type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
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
	_install_icons
	install -Dm644 "${srcdir}/squashfs-root/usr/share/applications/${_appname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}