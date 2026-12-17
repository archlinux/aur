# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=encryptednotepad2-bin
_pkgname=EncryptedNotepad2
pkgver=0.7
pkgrel=1
pkgdesc="A Notepad-like simple text editor where files are saved (and later loaded) encrypted with AES-256."
arch=('x86_64')
url="https://github.com/ivoras/EncryptedNotepad2"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'hicolor-icon-theme'
	'glibc'
)
source=(
	"${pkgname%-bin}-${pkgver}::${url}/releases/download/v${pkgver}/${_pkgname}-linux-amd64"
	"${pkgname%-bin}-${pkgver}.png::https://raw.githubusercontent.com/ivoras/EncryptedNotepad2/v${pkgver}/Icon.png"
)
sha256sums=('c34e263d7de9ceea609155225a8bf8d0bf94e4f6fd3b32de5b43e1f96f6f01b7'
            'ad400eddfc045110533be8ebf84254a8dbee94202e1503799b81804832d27f97')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/${pkgname%-bin}-${pkgver}.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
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
	gendesk -q -f -n \
		--pkgname="${pkgname%-bin}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Utility" \
		--name="${_pkgname}" \
		--exec="${pkgname%-bin} %U"
}
package() {
	install -Dm755 "${srcdir}/${pkgname%-bin}-${pkgver}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
}