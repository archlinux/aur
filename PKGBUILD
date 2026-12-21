# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: XelK
# Contributor: Javier Tiá <javier dot tia at gmail dot com>
pkgname=vnote-bin
_pkgname=VNote
pkgver=4.20.0
pkgrel=1
pkgdesc="A Qt-based, free and open source note-taking application, focusing on Markdown now."
arch=(
	'aarch64'
	'x86_64'
)
url="https://docs.vnote.fun/"
_ghurl="https://github.com/vnotex/vnote"
license=('LGPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'nss'
	'freetype2'
	'fribidi'
	'alsa-lib'
	'libx11'
	'qt6-declarative'
	'libxcb'
	'qt6-webengine'
	'qt6-svg'
	'qt6-5compat'
	'qt6-webchannel'
)
options=(
	'!strip'
	'!emptydirs'
	'!staticlibs'
)
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.AppImage::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-arm64.AppImage")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.AppImage::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x64.AppImage")
sha256sums=('b7809c741076bf1cefd65d9a2c3b9d32e12e7cff606d2b5552007c4291d8e65d')
sha256sums_aarch64=('1ec527463590528d06b6f785701107f643c5cdb8d8dcf7525e678427f7b66ea6')
sha256sums_x86_64=('c10dc68e28930001066b5b32b2b655b1f99941c2b437b884d38353b320eb1e8e')
_get_app_dir() {
	printf '%s\n' "${srcdir}/squashfs-root"
}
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
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${pkgname%-bin}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	_app_dir="$(_get_app_dir)"
	rm -rf "${_app_dir}"
	"${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage" --appimage-extract > /dev/null
	find "${_app_dir}" -type d -perm 700 -exec chmod 755 {} +
	find "${_app_dir}/usr/share/doc" -type f -perm 777 -exec chmod 444 {} +
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${_app_dir}/usr/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	_install_icons
	install -Dm644 "${_app_dir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
}