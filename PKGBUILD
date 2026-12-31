# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Contributor: irmluity <45vw4yz8g@mozmail.com>
pkgname=singland-bin
_pkgname=Singland
pkgver=0.1.0
pkgrel=1
pkgdesc="A clean, lightweight cross-platform desktop client for sing-box."
arch=(
	'aarch64'
	'x86_64'
)
url="https://github.com/net-breaker/sing-land"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'webkit2gtk-4.1'
	'gstreamer'
)
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/net-breaker/sing-land/v${pkgver}/LICENSE")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
sha256sums=('b5ec9ebd07c48d04b6bcb387e892fa8621ca66dd919810d68f06b2a136ddd47e')
sha256sums_aarch64=('256dbea0d78698b0d3e11f3ff715ef76361e5ecd522ad784830d29b6690f5e1d')
sha256sums_x86_64=('a3dc3d6cd98647245718555ed6aa7c4fca94ab573900c499b55b694593a93a3d')
_install_icons() {
	local _dst="${pkgdir}/usr/share/icons/hicolor" _app="${pkgname%-bin}" _icon _ext _size _w _h
	while IFS= read -r -d '' _icon; do
		_ext=${_icon##*.}; _size=scalable
		[[ $_ext == png ]] && read -r _w _h < <(od -An -tu4 --endian=big -j16 -N8 "$_icon") &&
			[[ $_w =~ ^[0-9]+$ && $_h =~ ^[0-9]+$ ]] && _size="${_w}x${_h}"
		install -Dm644 "$_icon" "${_dst}/${_size}/apps/${_app}.${_ext}"
	done < <(find "${1:-$srcdir}" \( -path '*icons/hicolor/*' -o -path '*/share/pixmaps/*' \) \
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
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}