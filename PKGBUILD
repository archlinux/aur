# Maintainer: ahmedmoselhi
# Co-Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: raininja <dandenkijin ad gmail dot com>
# Contributor: eagleeyetom <eagleeyetom at gmail dot com>
# Contributor: dalto <dalto at fastmail dot com>
pkgname=slimjet
_pkgname="flashpeak-${pkgname}"
pkgver=52.0.0.0
# curl -s https://nwjs.io/versions.json | jq -r 'limit(1; .versions[] | select(.components.chromium | startswith("137.")) | .version)'
# strings src/opt/slimjet/slimjet | grep -Eo '^Chrome/([0-9]+(\.[0-9]+)+)' | head -n 1
pkgrel=1
pkgdesc="Fast, smart and powerful browser based on Blink."
arch=('x86_64')
url="https://www.slimjet.com"
_dlurl="https://www.slimjetbrowser.com"
_libffmpegverurl="https://github.com/nwjs-ffmpeg-prebuilt/nwjs-ffmpeg-prebuilt"
license=('LicenseRef-freeware')
depends=(
	'alsa-lib'
	'nspr'
	'nss'
	'at-spi2-core'
	'libxrandr'
	'libxcomposite'
	'libxdamage'
	'pango'
	'cairo'
	'mesa'
	'libxkbcommon'
	'libcups'
	'hicolor-icon-theme'
)
optdepends=(
	'kdialog: needed for file dialogs in KDE'
	'ttf-liberation: fix fonts for some PDFs'
)
makedepends=(
	'jq'
	'curl'
	'wget'
)
options=(
	'!emptydirs'
	'!strip'
)
source=(
	"${pkgname}-${pkgver}.deb::${_dlurl}/release/${pkgname}_amd64.deb"
	#"${pkgname}-${pkgver}.deb::${url}/release/${pkgname}_amd64.deb"
)
sha256sums=('SKIP')
pkgver() {
	cat "${srcdir}/.pkgver" 2>/dev/null || echo "${pkgver}"
}
_get_ffmpeg() {
	_slimjetver="$(strings ${srcdir}/opt/${pkgname}/${pkgname} | grep -oE '\b[0-9]{2,3}\.0\.[0-9]{3,4}\.[0-9]{1,3}\b' | sort -Vu | tail -n1 | cut -d. -f1)"
	_slimjetver="${_slimjetver}."
	_ffmpegver="$(curl -s https://nwjs.io/versions.json | jq -r --arg v "${_slimjetver}" 'limit(1; .versions[] | select(.components.chromium | startswith($v))).version // empty')"
	echo -e "The chromium version of ${pkgname} is: \033[1;31m${_slimjetver}\033[0m"
	echo -e "So the ffmpeg version should be: \033[1;31m${_ffmpegver}\033[0m"
	wget -c "${_libffmpegverurl}/releases/download/${_ffmpegver#v}/${_ffmpegver#v}-linux-x64.zip" -O "${srcdir}/libffmpeg.zip"
	bsdtar -xf "${srcdir}/libffmpeg.zip"
}
makedepends+=('imagemagick')
_generate_icons() {
	local _src="${srcdir}/opt/${pkgname}/product_logo_256.png" _max _size
	local _dir="${pkgdir}/usr/share/icons/hicolor"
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
	bsdtar -xf "${srcdir}/control."*
	sed -n 's/^Version:[[:space:]]*//p' "${srcdir}/control" > "${srcdir}/.pkgver"
	sed -i -e "
		s/\/usr\/bin\/${_pkgname}/${_pkgname}/g
		s/Icon=${_pkgname}/Icon=${pkgname}/g
	" "${srcdir}/usr/share/applications/${pkgname}.desktop"
	find "${srcdir}" -type d -exec chmod 755 {} +
	chmod 0755 "${srcdir}/opt/${pkgname}/${pkgname}-sandbox"
	sed -i "s/opt\/${pkgname}/usr\/lib\/${pkgname}/g" "${srcdir}/usr/share/gnome-control-center/default-apps/${pkgname}.xml"
	sed -i "s/opt\/${pkgname}/usr\/lib\/${pkgname}/g" "${srcdir}/usr/share/menu/${pkgname}.menu"
	_get_ffmpeg
}
package() {
	install -Dm755 -d "${pkgdir}/usr/"{bin,lib}
	cp -a "${srcdir}/opt/${pkgname}" "${pkgdir}/usr/lib"
	ln -sf "/usr/lib/${pkgname}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
	install -Dm644 "${srcdir}/libffmpeg.so" -t "${pkgdir}/usr/lib/${pkgname}"
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/pixmaps/${pkgname}.xpm" -t "${pkgdir}/usr/share/pixmaps"
	install -Dm644 "${srcdir}/usr/share/menu/${pkgname}.menu" -t "${pkgdir}/usr/share/menu"
	install -Dm644 "${srcdir}/usr/share/gnome-control-center/default-apps/${pkgname}.xml" \
		-t "${pkgdir}/usr/share/gnome-control-center/default-apps"
	chmod 4755 "${pkgdir}/usr/lib/${pkgname}/${pkgname}-sandbox"
}