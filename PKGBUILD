# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=discord-history-tracker-bin
_pkgname=DiscordHistoryTracker
pkgver=47.5
pkgrel=1
pkgdesc="Desktop app & browser script that saves Discord chat history into a file, and an offline viewer that displays the file."
arch=('x86_64')
url="https://dht.chylex.com/"
_ghurl="https://github.com/chylex/Discord-History-Tracker"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'glibc'
	'libgcc'
	'libstdc++'
	'hicolor-icon-theme'
	'zlib'
)
makedepends=(
	'gendesk'
)
options=(
	'!strip'
)
source=(
	"${pkgname%-bin}-${pkgver}.zip::${_ghurl}/releases/download/v${pkgver}/linux-x64.zip"
	"${pkgname%-bin}-${pkgver}.png::https://raw.githubusercontent.com/chylex/Discord-History-Tracker/v${pkgver}/app/Resources/Icons/256.png"
	"LICENSE-${pkgver}.md::https://raw.githubusercontent.com/chylex/Discord-History-Tracker/v${pkgver}/LICENSE.md"
)
sha256sums=('d4f33ba07b6cb3f7de1b700cb4497c34702322ed5bb42671cbebe28dc52cc6bf'
			'44042026cb69b982e6161587f394ec7d17a02d240adfb11f996f15c0b1e2503a'
			'd8c316ff6707f6cae3b874ed41b4c69c71d4aa52526abe4433927a0d06346115')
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
		--categories="AudioVideo" \
		--name="${_pkgname}" \
		--exec="${pkgname%-bin}"
}
package() {
	install -Dm755 "${srcdir}/${_pkgname}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}