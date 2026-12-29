# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=mootool-next-flutter-bin
_pkgname=MooTool-Next-Flutter
_debname=com.rememberber.mootool.next.flutter
pkgver=0.6.0
pkgrel=1
pkgdesc="Handy tool set for developers."
arch=('x86_64')
url="https://mootool.luoboduner.com/"
_ghurl="https://github.com/rememberber/MooTool"
license=('MIT')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'glibc'
	'hicolor-icon-theme'
	'libgcc'
	'pango'
	'gtk3'
	'cairo'
	'libepoxy'
)
options=(
	'!strip'
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${_ghurl}/releases/download/next-flutter-v${pkgver}/${_pkgname}-${pkgver}-linux-x64.deb"
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/rememberber/MooTool/next-flutter-v${pkgver}/LICENSE.txt"
)
sha256sums=('d6875b8f3b2ec403aa2f363954fe73f1426f0cdf23ffcb02ab18639c21fb7db1'
			'91930d61ff6e2bd3ceaf0ac0de4431d4ede9a9a940ca327367820df54762e333')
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
}
package() {
	install -Dm755 "${srcdir}/usr/bin/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	_install_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_debname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}