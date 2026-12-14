# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=quba-bin
_pkgname=Quba
pkgver=2.1.0
pkgrel=1
pkgdesc="A cross platform open source application to display structured (i.e., XML) and hybrid (Factur-X/ZUGFeRD PDF) electronic invoices."
arch=('x86_64')
url="https://github.com/ZUGFeRD/quba-viewer"
license=('Apache-2.0')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'alsa-lib'
	'at-spi2-core'
	'nss'
	'nspr'
	'hicolor-icon-theme'
	'libxxf86vm'
	'fontconfig'
	'cairo'
	'libcups'
	'libxkbcommon'
	'pango'
	'libglvnd'
	'libxi'
	'libxcomposite'
	'libxtst'
	'mesa'
	'libxdamage'
	'libxfixes'
	'libxrandr'
	'libxrender'
	'libdrm'
	'libxcursor'
)
options=(
	'!emptydirs'
	'!strip'
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-linux-x64.deb"
	"${pkgname%-bin}.sh"
)
sha256sums=('e890e5765d4f2df979ca3e96b7fcd2501ecb7b7015582524ab25d32d3f971aa7'
            '32b37ffc525378a5ee197ee3b21e523ac5971f4dfe19c7a9c78484433033c16b')
makedepends+=('imagemagick')
_generate_icons() {
	local _src="${srcdir}/opt/${_pkgname}/${pkgname%-bin}/lib/${_pkgname}.png" _max _size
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
		s/@runname@/bin\/${_pkgname}/g
	" "${srcdir}/${pkgname%-bin}.sh"
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/^Categories=.*/Categories=Utility;/g
		s/^Exec=.*/Exec=${pkgname%-bin}/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${srcdir}/opt/${_pkgname}/${pkgname%-bin}/lib/${pkgname%-bin}-${_pkgname}.desktop"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${srcdir}/opt/${_pkgname}/${pkgname%-bin}/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/opt/${_pkgname}/${pkgname%-bin}/lib/${pkgname%-bin}-${_pkgname}.desktop" \
		"${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
}