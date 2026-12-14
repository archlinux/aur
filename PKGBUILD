# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=lotti-bin
_pkgname=Lotti
_debname="com.matthiasn.${pkgname%-bin}"
_pkgver=1.1.135
_subver=4525
pkgver="${_pkgver}+${_subver}"
pkgrel=1
pkgdesc="A private logbook with a staff of personal AI assistants. Agents read what you record and propose what to do next — you approve the changes. End-to-end encrypted sync between your own devices — servers only ever see ciphertext. Local AI optional."
arch=('x86_64')
url="https://matthiasn.github.io/lotti/"
_ghurl="https://github.com/matthiasn/lotti"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'pango'
	'gdk-pixbuf2'
	'mpv'
	'gtk3'
	'libkeybinder3'
	'libsecret'
	'libepoxy'
	'cairo'
	'at-spi2-core'
	'harfbuzz'
	'libxmu'
	'gstreamer'
	'gst-plugins-base-libs'
	'ffmpeg'
)
source=(
	"${pkgname%-bin}-${pkgver}-x86_64.AppImage::${_ghurl}/releases/download/${pkgver}/${_pkgname}-${_pkgver}-x86_64.AppImage"
	"${pkgname%-bin}.sh"
)
sha256sums=('ec63786df273618078e1e1707b05214a7ad5d2390a13d77e5454b1a8f27df357'
            'd7002fa1a9ae60749490e982fa8a4f4622f7381b02559f5b014df033c0773a3c')
_get_app_dir() {
	printf '%s\n' "${srcdir}/squashfs-root"
}
_install_icons() {
	local _s="${1:-$srcdir}" _n="${pkgname%-bin}" _i _e _z
	while IFS= read -r -d '' _i; do
		_e=${_i##*.}
		_z=scalable
		[[ $_e == png ]] && _z=$(od -An -tu4 --endian=big -j16 -N8 "$_i" | \
			awk '{print $1"x"$2}')
		[[ $_z =~ ^[0-9]+x[0-9]+$ ]] || _z=scalable
		install -Dm644 "$_i" "${pkgdir}/usr/share/icons/hicolor/$_z/apps/$_n.$_e"
	done < <(find "$_s" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
		-type f \( -name '*.png' -o -name '*.svg' \) -print0 2>/dev/null)
}
prepare() {
	_app_dir="$(_get_app_dir)"
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/parecord/g
	" "${srcdir}/${pkgname%-bin}.sh"
	rm -rf "${_app_dir}"
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	"${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage" --appimage-extract > /dev/null
	sed -i "s/^Icon=.*/Icon=${pkgname%-bin}/g" "${_app_dir}/usr/share/applications/${_debname}.desktop"
	sed -i "s/${_debname}/${pkgname%-bin}/g" "${_app_dir}/usr/share/metainfo/${_debname}.metainfo.xml"
	ln -sf "/usr/bin/ffmpeg" "${_app_dir}/usr/bin/${pkgname%-bin}"
}
package() {
	_app_dir="$(_get_app_dir)"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	cp -a "${_app_dir}/usr/"{bin,lib} "${pkgdir}/usr"
	install -Dm644 "${_app_dir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	_install_icons
	install -Dm644 "${_app_dir}/usr/share/metainfo/${_debname}.metainfo.xml" "${pkgdir}/usr/share/metainfo/${pkgname%-bin}.metainfo.xml"
}