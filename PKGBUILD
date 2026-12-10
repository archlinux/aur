# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=anytxt-bin
_pkgname=Anytxt
_debname="com.cbewin.${pkgname%-bin}"
pkgver=1.3.3822
pkgrel=1
pkgdesc="Desktop search tool for file content."
arch=(
	'aarch64'
	'x86_64'
)
url="https://anytxt.net.cn/"
_sfurl="https://downloads.sourceforge.net/project/anytxt"
license=('LicenseRef-freeware')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'mtdev'
	'libgudev'
	'xcb-util'
	'qt5-base'
	'libxcrypt-compat'
	'pcre'
	'libice'
	'libxml2-legacy'
	'libjpeg6-turbo'
	'libevdev'
	'libpng'
	'libxau'
	'hicolor-icon-theme'
	'libwebp'
)
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_sfurl}/${_pkgname}_${pkgver}_Linux_Arm_64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_sfurl}/${_pkgname}_${pkgver}_Linux_X86_64.deb")
sha256sums=('435c115746fad1de33016432bde0d30c7937d57faa652ab714706ebb0a09fd7e')
sha256sums_aarch64=('e49d6426e40c6535fdfffc6ce7ba3264796cbd05ecbb1b6531cddbc0353e8802')
sha256sums_x86_64=('42ff2deeb445828ad3eaf2a6287ff45bfe606c9a77ff9eda4e6c9177d9b08d43')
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
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/ATGUI/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/\/opt\/apps\/${_debname}\/files\/ATGUI/${pkgname%-bin}/g
		s/\/usr\/share\/icons\/hicolor\/256x256\/apps\/${_debname}.png/${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/${_debname}.desktop"
	rm -rf "${srcdir}/opt/apps/${_debname}/usr"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${srcdir}/opt/apps/${_debname}/files/"* "${pkgdir}/usr/lib/${pkgname%-bin}"
	_install_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	ln -sf "/usr/lib/${pkgname%-bin}/ATGUI" "${pkgdir}/usr/bin/atgui"
}