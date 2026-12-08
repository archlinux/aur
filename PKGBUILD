# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=ultira-bin
_pkgname=Ultira
pkgver=0.1.3
pkgrel=1
pkgdesc="Electron app to see your Jira issue list, current issue, issue comments, commits and edits and it's pull request status - All at one glance."
arch=('x86_64')
url="https://github.com/DanielTerletzkiy/ultira"
license=('LicenseRef-custom')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
    'hicolor-icon-theme'
    'libxkbcommon'
    'libxkbcommon-x11'
    'dbus'
)
makedepends=(
    'imagemagick'
)
source=("${pkgname%-bin}-${pkgver}-x86_64.AppImage::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-${CARCH}.AppImage")
sha256sums=('9b33c1e366200f3a831c1750fe37e7642e31d49657e4c83d877e6772429fcb00')
_generate_icons() {
	local _src="${srcdir}/squashfs-root/usr/share/icons/hicolor/256x256/apps/${pkgname%-bin}.png" _s _max _last=0 _sizes=()
	_max=$(magick identify -format '%[fx:min(w,h)]' "${_src}") || return 1
	for (( _s=16; _s<=_max; _s*=2 )); do
		_sizes+=("$_s"); _last=$_s; (( _s<=64 && _s*3/2<=_max )) && { _sizes+=("$((_s*3/2))"); _last=$((_s*3/2)); }
	done
	for _s in "${_sizes[@]}"; do
		install -d "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps"; magick "${_src}" -background none -filter Lanczos -resize "${_s}x${_s}^" -gravity center -extent "${_s}x${_s}" -strip -define png:compression-level=9 "${pkgdir}/usr/share/icons/hicolor/${_s}x${_s}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	rm -rf "${srcdir}/squashfs-root"
	"${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage" --appimage-extract > /dev/null
}
package() {
	install -Dm755 "${srcdir}/squashfs-root/usr/bin/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	_generate_icons
	install -Dm644 "${srcdir}/squashfs-root/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
}