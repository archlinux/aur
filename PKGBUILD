# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=timbornemann
_gitname=Open-Git-Control
_appname=${_gitname,,}
pkgname=${_appname}-bin
pkgdesc="Free, open-source desktop Git client with visual history, GitHub workflows, conflict resolution, secret scanning and optional AI-assisted commits"

pkgver=3.3.2
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('linux-amd64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

makedepends=('imagemagick')
depends=('glibc' 'libgcc' 'glib2' 'gtk3' 'libxfixes' 'libxkbcommon' 'at-spi2-core' 'libxrandr' 'cairo' 'nspr' 'systemd-libs' 'expat' 'libcups' 'libxdamage' 'nss' 'dbus' 'libx11' 'pango' 'fontconfig' 'libxcomposite' 'mesa' 'libxcb' 'alsa-lib' 'libxext' 'hicolor-icon-theme')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.deb::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${pkgver}-${_barch[0]}.deb")
sha256sums=('56668e485802a6ea806f972cca1ce0e3725b8a1d324d06aedd7d242294dd3220'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('77557f4b548ca7e31c3efafcd2bd2759ef1969924ff005199f47a6e788ef6a79')


package() {
	cd "${srcdir}/" || exit

	tar -xf "data.tar.xz" -C "${pkgdir}"

	rm -rf "${pkgdir}/usr/share/doc/${_appname}"

	mv "${pkgdir}/usr/share/applications/${_gitname}.desktop" "${pkgdir}/usr/share/applications/${_appname}.desktop"
	rm -rf "${pkgdir}/usr/share/applications/${_appname}-recovery.desktop"

	magick mogrify -resize 512x512 "${pkgdir}/usr/share/icons/hicolor/3378x3378/apps/${_appname}.png"
	mv "${pkgdir}/usr/share/icons/hicolor/3378x3378" "${pkgdir}/usr/share/icons/hicolor/512x512"
	chmod 644 "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_appname}.png"

	install -dm755 "${pkgdir}/usr/bin/"
	ln -sf "/opt/${_gitname}/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
