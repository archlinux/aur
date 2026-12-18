# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=blink
pkgname="${_appname}-player-bin"
_pkgname=Blink
pkgver=1.0.0_beta01
pkgrel=1
pkgdesc="Modern Desktop Jellyfin Client made with Tauri and React ⚛️."
arch=('x86_64')
url="https://github.com/prayag17/Blink"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
    'gtk3'
    'gdk-pixbuf2'
    'webkit2gtk-4.1'
)
source=("${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver//_/-}/${_pkgname}_1.0.0-beta.1_amd64.deb")
sha256sums=('4a04386e340abe920cf86c736f9f0f8be3268543661d7db572caec713f545995')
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
    bsdtar -xf "${srcdir}/data."*
    sed -i -e "
        s/^Comment=.*/Comment=${pkgdesc}/g
        s/^Exec=.*/Exec=${pkgname%-bin}/g
        s/^Icon=.*/Icon=${pkgname%-bin}/g
    " "${srcdir}/usr/share/applications/${_pkgname}.desktop"
}
package() {
    install -Dm755 "${srcdir}/usr/bin/${_appname}" "${pkgdir}/usr/bin/${pkgname%-bin}"
    [ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
    _install_icons
    install -Dm644 "${srcdir}/usr/share/applications/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
}