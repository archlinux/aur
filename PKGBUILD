# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# PKGBUILD inspiration from fira-code
pkgbase=lucide-font
pkgname=({eot,ttf,woff,woff2}-"${pkgbase}")
_fontname=Lucide
pkgver=1.94.0
pkgrel=1
pkgdesc='Beautiful & consistent icon toolkit made by the community.'
arch=("any")
url="https://lucide.dev"
_ghurl="https://github.com/lucide-icons/lucide"
license=('ISC')
source=(
	"${pkgbase}-${pkgver}.zip::${_ghurl}/releases/download/${pkgver}/${pkgbase}-${pkgver}.zip"
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/lucide-icons/lucide/${pkgver}/LICENSE"
)
sha256sums=('e389c505a888c9ef8efdf674a9012c6eaca6e73b44f3d03ad41bb8ce26121cf6'
			'b495047bd93a9b06913511076f504daba17d5bbeb3e0650f3bb53a4220329c57')
function _package {
	local _pkgname=$1
	local ext="${_pkgname%%-*}"
	cd "${srcdir}/${pkgbase}"
	local fonts=("${pkgbase%-font}.${ext}")
	local installdir="${ext^^}"
	install -Dm755 -d "${pkgdir}/usr/share/fonts/${installdir}"
	local font
	for font in "${fonts[@]}"; do
		install -Dm644 "${font}" "${pkgdir}/usr/share/fonts/${installdir}"
	done
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE"
}
for _pkgname in "${pkgname[@]}"; do
	eval "function package_${_pkgname}() { _package ${_pkgname}; }"
done