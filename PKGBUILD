# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=himirage
pkgname="photosir-${_appname}-bin"
_pkgname="cn.photosir.${_appname}"
_armver=5.5.6.60629
_x86ver=5.5.4.60629
case "${CARCH}" in
	aarch64)	pkgver="${_armver}"	;;
	x86_64)		pkgver="${_x86ver}"	;;
esac
pkgrel=1
pkgdesc="A multifunctional image processing software.悟空图像是一款多功能图像处理软件."
arch=(
	'aarch64'
	'x86_64'
)
license=('GPL-2.0-or-later')
url="https://photosir.com"
conflicts=(
	"${pkgname%-bin}"
	"${_pkgname}"
)
provides=("${pkgname%-bin}")
depends=(
	'gtk3'
	'nspr'
	'nss'
	'postgresql-libs'
	'qt5-base'
	'qt5-declarative'
	'qt5-location'
	'qt5-multimedia'
	#'qt5-quickcontrols2'
	#'qt5-remoteobjects'
	'qt5-sensors'
	'qt5-speech'
	'qt5-svg'
	'qt5-tools'
	'qt5-wayland'
	'qt5-webchannel'
	'qt5-webengine'
	'qt5-websockets'
	'qt5-xmlpatterns'
	'qt6-declarative'
	'qt6-multimedia'
	'unixodbc'
	'xcb-util'
	'xcb-util-image'
	'xcb-util-keysyms'
	'xcb-util-renderutil'
	'xcb-util-wm'
	'qt6-webengine'
	#'libspeechd'
	'libjpeg6-turbo'
	'libheif'
	'libavif'
	'libde265'
	'qt5-serialport'
	'qt5-x11extras'
)
options=('!strip')
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${_armver}-aarch64.deb::https://cdn.photosir.cn/package/uos/60629/${_pkgname}_${_armver}-arm64.deb")
source_x86_64=("${pkgname%-bin}-${_x86ver}-x86_64.deb::https://cdn.photosir.cn/package/uos/60629/${_pkgname}_${_x86ver}-amd64.deb")
sha256sums=('a9c8a60579dcc0f10e684c866024a98f4b79663565bad2b28aab824f273fed8b')
sha256sums_aarch64=('c446d0ad4b495c6f7878032a44ed8b2be6e0416879d04a7ba6d79df317875faf')
sha256sums_x86_64=('8f8cf950d7e3a084d2af66de047ef086c6794cf374aade86dfec3ca40bc9db13')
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
	bsdtar -xf "${srcdir}/data."*
	_date=$(sed -n 's|.*appdata/\([0-9]\{8\}\)\.txt.*|\1|p' \
		"${srcdir}/opt/apps/${_pkgname}/files/himirage.sh" | head -n 1)
	[[ ${_date} =~ ^[0-9]{8}$ ]] || {
		echo "Failed to extract appdata date from himirage.sh" >&2
		return 1
	}
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${_appname}/g
		s/@date@/${_date}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	sed -i -e "
		s/\/opt\/apps\/${_pkgname}\/files\/himirage.sh/${pkgname%-bin}/g
		s/Icon=${_pkgname}/Icon=${pkgname%-bin}/g
		s/Name=${_pkgname}/Name=${pkgname%-bin}/g
	" "${srcdir}/opt/apps/${_pkgname}/entries/applications/${_pkgname}.desktop"
}
package(){
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${srcdir}/opt/apps/${_pkgname}/files/"* "${pkgdir}/usr/lib/${pkgname%-bin}/"
	install -Dm644 "${srcdir}/opt/apps/${_pkgname}/entries/applications/${_pkgname}.desktop" \
		"${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	_install_icons
	install -Dm644 "${srcdir}/opt/apps/${_pkgname}/entries/mime/packages/${_appname}-file.xml" "${pkgdir}/usr/share/mime/packages/${pkgname%-bin}.xml"
	install -Dm644 "${srcdir}/opt/apps/${_pkgname}/files/doc/${_pkgname}/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}