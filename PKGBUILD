# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
# contributor: Asuka Minato <asukaminato at nyan dot eu dot org>
pkgname=whoisdigger-bin
_pkgname=WhoisDigger
pkgver=1.26.3
pkgrel=1
pkgdesc="Bulk Domain WHOIS/RDAP/DNS Lookup Tool built with Tauri"
arch=(
	'aarch64'
	'x86_64'
)
url="https://supermarsx.github.io/whoisdigger"
_ghurl="https://github.com/supermarsx/whoisdigger"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'webkit2gtk-4.1'
	'openssl-3'
)
source=("LICENSE-${pkgver}.md::https://raw.githubusercontent.com/supermarsx/whoisdigger/v${pkgver}/license.md")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}-linux-x64.deb")
sha256sums=('f4b49e32f0a85a903bcc38bd05cbd3b6c7b213c21c2f3d728f3bfe6f6bc316b6')
sha256sums_aarch64=('80f0a803cda21597a89c7df1ae4540fb93a8f1ba1c76b115f717706a604515a3')
sha256sums_x86_64=('94bf1305d62eabb284927c52c41731401e98cdb63f8505f656a4c28e9e808b42')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/share/icons/hicolor/600x600@2/apps/${pkgname%-bin}-gui.png"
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
	bsdtar -xf "${srcdir}/data."*
	sed -i -e "
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
}
package() {
	install -Dm755 "${srcdir}/usr/bin/"* -t "${pkgdir}/usr/bin"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}