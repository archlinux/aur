# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
_appname=memos
pkgname="${_appname}pot-bin"
_pkgname=Memospot
pkgver=1.0.7
pkgrel=1
pkgdesc="Self-contained desktop version of Memos -a privacy-first, lightweight note-taking service."
arch=('x86_64')
url="https://memospot.github.io/"
_ghurl="https://github.com/memospot/memospot"
license=('BlueOak-1.0.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'webkit2gtk-4.1'
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${_ghurl}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb"
	"LICENSE-${pkgver}.md::https://raw.githubusercontent.com/memospot/memospot/v${pkgver}/LICENSE.md"
)
sha256sums=('3dc82a573212f63d26af2f054def11a1159599167f93ad050bcc80fe635f40f7'
			'5f279601a1d1c2da10ef493b295bd1ee75fe3d50afdc43ca297769a22ad6d895')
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
}
package() {
	install -Dm755 "${srcdir}/usr/bin/"* -t "${pkgdir}/usr/bin"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	_install_icons
	install -Dm644 "${srcdir}/usr/share/applications/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}