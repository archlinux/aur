# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_pkgname=frhelper
pkgname="eusoft-${_pkgname}-bin"
pkgver=26.11.4
pkgrel=1
pkgdesc="Authoritative French dictionary software, an essential tool for French learners.法语助手,权威的法语词典软件,法语学习者必备的工具."
arch=('x86_64')
url="https://www.eudic.net/v4/fr/app/frhelper"
license=('LicenseRef-custom')
conflicts=(
	"${pkgname%-bin}"
	"${_pkgname}"
)
depends=(
	'nss'
	'alsa-lib'
	'libdrm'
	'mesa'
	'harfbuzz'
	'fontconfig'
	'libx11'
	'libxcb'
	'zlib'
	'pipewire-jack'
)
options=(
	'!strip'
	'!emptydirs'
)
source=(
	"${pkgname%-bin}-${pkgver}-x86_64.AppImage::https://static.eudic.net/pkg/${_pkgname}.AppImage?v=${pkgver}"
	"LICENSE.html"
	"${pkgname%-bin}.sh"
)
sha256sums=('54b3547355e4f80aa3e5eddd41437415137d2c2a09feda0944c39c47921af09c'
			'c12c477048571d64eb8651ec470bfc1b3b738b591cfce0322eeadbe921a86917'
			'201a36e0ee0aa94382edf92857d19862c819bb0878f367cdbbf23f2785223031')
makedepends+=('imagemagick')
_generate_icons() {
	local _src="${srcdir}/squashfs-root/com.eusoft.${_pkgname}.png" _max _size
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
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${_pkgname}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	rm -rf "${srcdir}/squashfs-root"
	grep "X-AppImage-Version" "${srcdir}/squashfs-root/default.desktop" | sed "s/X-AppImage-Version=//g" > "${srcdir}/.pkgver"
	sed -i -e "
		s/\/usr\/share\/${_pkgname}\/AppRun/env QT_AUTO_SCREEN_SCALE_FACTOR=1 QT_IM_MODULE=fcitx QT_QPA_PLATFORM=\"xcb\" ${pkgname%-bin}/g
		s/Icon=com.eusoft.${_pkgname}/Icon=${pkgname%-bin}/g
	" "${srcdir}/squashfs-root/default.desktop"
	ln -sf "/usr/lib/qt/plugins/platforminputcontexts/libfcitx"*.so "${srcdir}/squashfs-root/plugins/platforminputcontexts/"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${srcdir}/squashfs-root/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	install -Dm644 "${srcdir}/squashfs-root/default.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	_generate_icons
	install -Dm644 "${srcdir}/LICENSE.html" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}