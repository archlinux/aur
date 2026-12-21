# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=gridplayer-appimage
_pkgname=GridPlayer
_appname="com.vzhd1701.${pkgname%-appimage}"
pkgver=0.7.0
pkgrel=1
pkgdesc="Simple VLC-based media player that can play multiple videos at the same time."
arch=(
	'aarch64'
	'x86_64'
)
url="https://github.com/vzhd1701/gridplayer"
license=('GPL-3.0-or-later')
provides=("${pkgname%-appimage}=${pkgver}")
conflicts=("${pkgname%-appimage}")
depends=('hicolor-icon-theme')
options=('!strip')
_install_path="/usr/lib/appimages"
source_aarch64=("${pkgname%-appimage}-${pkgver}-aarch64.AppImage::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-aarch64.AppImage")
source_x86_64=("${pkgname%-appimage}-${pkgver}-x86_64.AppImage::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64.AppImage")
sha256sums_aarch64=('fd14cac13c19eeccf8a77159b1603171916e41fb44320c5e963044112f691200')
sha256sums_x86_64=('9c9e8db9f3c0478098480bf9b9a8b4bb440e7390c4e25f766506545202b5f094')
_install_icons() {
	_search_dir="${1:-$srcdir}"; _app_name="${pkgname%-bin}"
	while IFS= read -r -d '' _icon; do
		_icon_ext=${_icon##*.}; _icon_size=scalable
		[[ $_icon_ext == png ]] && {
			_icon_size=$(od -An -tu4 --endian=big -j16 -N8 "$_icon" | awk '{print $1"x"$2}')
			[[ $_icon_size =~ ^[0-9]+x[0-9]+$ ]] || _icon_size=scalable
		}
		install -Dm644 "$_icon" "${pkgdir}/usr/share/icons/hicolor/${_icon_size}/apps/${_app_name}.${_icon_ext}"
	done < <(find "$_search_dir" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
		-type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
prepare() {
	chmod +x "${srcdir}/${pkgname%-appimage}-${pkgver}-${CARCH}.AppImage"
	rm -rf "${srcdir}/squashfs-root"
	"${srcdir}/${pkgname%-appimage}-${pkgver}-${CARCH}.AppImage" --appimage-extract > /dev/null
	sed -i "s/${_appname}/${pkgname%-appimage}/g" "${srcdir}/squashfs-root/${_appname}.desktop"
	sed -i "s/${_appname}/${pkgname%-appimage}/g" "${srcdir}/squashfs-root/usr/share/metainfo/${_appname}.appdata.xml"
	sed -i "s/${_appname}.gpls/${pkgname%-appimage}/g" "${srcdir}/squashfs-root/usr/share/mime/packages/${_appname}.xml"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-appimage}-${pkgver}-${CARCH}.AppImage" "${pkgdir}/${_install_path}/${pkgname%-appimage}.AppImage"
	install -Dm755 -d "${pkgdir}/usr/bin"
	ln -sf "${_install_path}/${pkgname%-appimage}.AppImage" "${pkgdir}/usr/bin/${pkgname%-appimage}"
	_install_icons
	install -Dm644 "${srcdir}/squashfs-root/${_appname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-appimage}.desktop"
	install -Dm644 "${srcdir}/squashfs-root/usr/share/metainfo/${_appname}.appdata.xml" "${pkgdir}/usr/share/metainfo/${pkgname%-appimage}.appdata.xml"
	install -Dm644 "${srcdir}/squashfs-root/usr/share/mime/packages/${_appname}.xml" "${pkgdir}/usr/share/mime/packages/${pkgname%-appimage}.xml"
}