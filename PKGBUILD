# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# Maintainer: qlrd <qlrddev at gmail dot com>
pkgname=krux-installer-bin
_pkgname="org.selfcustody.${pkgname%-bin}"
pkgver=0.0.25
pkgrel=2
pkgdesc="A GUI based application to flash Krux firmware on K210 based devices."
arch=('x86_64')
url="https://github.com/selfcustody/krux-installer"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'zlib'
	'hicolor-icon-theme'
)
source=(
	"${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_amd64.deb"
	"LICENSE-${pkgver}::https://raw.githubusercontent.com/selfcustody/krux-installer/v${pkgver}/LICENSE"
)
sha256sums=('db4b057efae85bc075a3039b325f117bc6a9c37324d815c377045ce4ffd3818b'
            '75486ea0af9309140ca6e2c401d7e67bea8f4892344e5707f6394dc5e83dfc44')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/share/icons/hicolor/512x512/apps/${pkgname%-bin}.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 22 24 32 48 64 96 128 192 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "${_src}[0]" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/^Exec=.*/Exec=${pkgname%-bin}/g
		s/Icon=.*/Icon=${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
}
package() {
	install -Dm755 "${srcdir}/usr/local/bin/${pkgname%-bin}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}