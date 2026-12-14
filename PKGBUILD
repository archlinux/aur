# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=tray-link-bin
_pkgname='Tray Link'
pkgver=3.2.0
pkgrel=1
pkgdesc="System tray application to provide a shortcut for your projects on vscode and github-desktop."
arch=(
	'aarch64'
	'x86_64'
)
url="https://tray-link-docs.vercel.app"
_ghurl="https://github.com/thejoaov/tray-link"
license=('MIT')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'gtk3'
	'gdk-pixbuf2'
	'webkit2gtk-4.1'
	'libayatana-indicator'
	'libappindicator'
)
source=("LICENSE-${pkgver}.md::https://raw.githubusercontent.com/thejoaov/tray-link/v${pkgver}/LICENSE.md")
source_aarch64=("${pkgname%-bin}-${pkgver}-aarch64.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_arm64.deb")
source_x86_64=("${pkgname%-bin}-${pkgver}-x86_64.deb::${_ghurl}/releases/download/v${pkgver}/${pkgname%-bin}_${pkgver}_amd64.deb")
sha256sums=('be00cde8cf7e88b67a13d34c071a6ac3aaf002c91ed7bb7959094350eb31be06')
sha256sums_aarch64=('8b1f1bd2764f33108018a0f7a9abcc8d8a1fcc1d42d67f84effc7bc100a23ed8')
sha256sums_x86_64=('3e7d5e4cc43fdee0fde35d8bb71314c599facacae4fd5c4de8406d124f4b8e98')
makedepends+=('imagemagick')
_generate_icons() {
	local _src="${srcdir}/usr/share/icons/hicolor/512x512/apps/${pkgname%-bin}.png" _max _size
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
	bsdtar -xf "${srcdir}/data."*
}
package() {
	install -Dm755 "${srcdir}/usr/bin/${pkgname%-bin}" -t "${pkgdir}/usr/bin"
	[ -d "${srcdir}/usr/lib" ] && cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	install -Dm644 "${srcdir}/LICENSE-${pkgver}.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}