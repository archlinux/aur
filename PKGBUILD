# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=winghexexplorer-bin
_pkgname=WingHexExplorer2
_debname="com.wingsummer.${pkgname%-bin}2"
pkgver=3.0.0
pkgrel=1
pkgdesc="A free, powerful, cross-platform hex editor.一个自由强大跨平台的十六进制编辑器"
arch=(
	'aarch64'
	'x86_64'
)
url="https://wing-summer.github.io/WingHexExplorer2Wiki"
_ghurl="https://github.com/Wing-summer/WingHexExplorer2"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'libglvnd'
	'hicolor-icon-theme'
	'xcb-util-cursor'
	'libcups'
	'freetype2'
	'libxkbcommon'
	'xcb-util-keysyms'
	'xcb-util-wm'
	'libxkbcommon-x11'
	'dbus'
	'fontconfig'
)
options=(
	'!strip'
	'!emptydirs'
)
source=("${pkgname%-bin}.sh")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x86_64.deb")
sha256sums=('67f2eae12b0a660635af4e47cf9c6752c5f1411f2811f1db9a2584b2644e8450')
sha256sums_aarch64=('5f79a6d4732d4a9cc86402d04c63942f6d165c6be74e829a34f8f0c197338a5f')
sha256sums_x86_64=('6a2ec0a5f1ff2f3d21698883a897fca4d7de06bcb1ec0f3cffd1c08f378cf52a')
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
		s/@runname@/${_pkgname}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	sed -i "
		s/Exec=${_pkgname}/Exec=${pkgname%-bin}/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/"{"${_debname}".desktop,"${_debname}".WingHexDiff.desktop,"${_debname}".WingHexScript.desktop}
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${srcdir}/usr/lib/${_pkgname}/"* "${pkgdir}/usr/lib/${pkgname%-bin}/"
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.WingHexDiff.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.WingHexDiff.desktop"
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.WingHexScript.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.WingHexScript.desktop"
	_install_icons
	install -Dm644 "${srcdir}/usr/share/mime/packages/x-winghex.xml" -t "${pkgdir}/usr/share/mime/packagees"
}