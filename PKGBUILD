# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=musicdock-bin
_pkgname=MusicDock
_zhsname="音乐坞"
pkgver=2.1.0
pkgrel=1
pkgdesc="Local-first liquid glass music player: Nine-source aggregated search, lossless priority download, automatic cover and lyrics archiving."
arch=('x86_64')
url="https://github.com/HRuiCcc/RuiC-MusicDock"
license=('MIT')
conflicts=("${pkgname%-bin}")
provides=("${pkgname%-bin}=${pkgver}")
depends=(
	'webkit2gtk-4.1'
	'hicolor-icon-theme'
	'gtk3'
)
options=(
	'!strip'
)
source=(
    "${pkgname%-bin}-${pkgver}.deb::${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-Linux-x64.deb"
    "LICENSE-${pkgver}::https://raw.githubusercontent.com/HRuiCcc/RuiC-MusicDock/v${pkgver}/LICENSE"
)
sha256sums=('6de58e3d44d6ea11a3cebf4ed2332022284223f91f9b16b52208b9d963ad66e5'
            '1b713ceeccf6731d85a01b8b182d6bbe6a72a4e538528893316721b9a04443ac')
makedepends+=('imagemagick')
_generate_icons() {
	_src="${srcdir}/usr/share/icons/hicolor/256x256/apps/${pkgname%-bin}.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	for _size in 16 22 24 32 48 64 96 128 192 256; do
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
		s/^Exec=.*/Exec=${pkgname%-bin} %U/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop"
}
package() {
	install -Dm755 -d "${pkgdir}/usr/bin"
	cp -a "${srcdir}/usr/lib" "${pkgdir}/usr/"
	ln -sf "/usr/lib/${pkgname%-bin}/${_pkgname}" "${pkgdir}/usr/bin/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${srcdir}/usr/share/applications/${pkgname%-bin}.desktop" -t "${pkgdir}/usr/share/applications"
	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}