# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=thiagomiranda3
_gitname=Getman
_appname=${_gitname,,}
pkgname=${_appname}-bin
pkgdesc="HTTP Client done right"

pkgver=1.38.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('linux-x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Unlincense')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

makedepends=('libappimage')
depends=('glibc' 'libgcc' 'libstdc++' 'glib2' 'mpv' 'fontconfig' 'wayland' 'gtk3' 'at-spi2-core' 'harfbuzz' 'pango' 'cairo' 'libepoxy' 'zlib' 'gdk-pixbuf2' 'hicolor-icon-theme')

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.AppImage::${_ghurl}/releases/download/${_gitversion}/${_gitname,,}-${_gitversion}-${_barch[0]}.AppImage")
sha256sums_x86_64=('2ee8f91db5e12d811e8ea974aa25e003a441b975ab047a6e560792bd735d4970')

_appimagefile="${_appname}-${CARCH}-${pkgver}.AppImage"
_root='squashfs-root'


prepare() {
	cd "${srcdir}/" || exit

	msg2 'Extracting the AppImage (This may take some time)... '

	chmod +x "${_appimagefile}"

	./"${_appimagefile}" --appimage-extract
}

package() {
	cd "${srcdir}/${_root}/" || exit

	install -dm755 "${pkgdir}/opt"
	cp -rfa "usr/bin" "${pkgdir}/opt/${_appname}"
	find "${pkgdir}/opt/${_appname}" -type d -exec chmod 755 {} +

	install -dm755 "${pkgdir}/usr/bin"
	ln -sf "/opt/${_appname}/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "${_appname}.desktop" -t "${pkgdir}/usr/share/applications/"

	install -Dm644 "${_appname}.png" -t "${pkgdir}/usr/share/icons/hicolor/256x256/apps/"
}
