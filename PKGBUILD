# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=javicordero
_gitname=cajonera
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="My file explorer: fast, lightweight and modern"

pkgver=0.9.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'glib2' 'gstreamer' 'libxcb' 'libxkbcommon' 'wayland' 'xdg-desktop-portal' 'hicolor-icon-theme')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname^}-${pkgver}-${arch[0]}.tar.gz")
sha256sums=('7d8eb9bfd9aa81b9df8f2cd7175f900ee0816002c7bc88a0ba791d3fddfc13e3')
sha256sums_x86_64=('a2b2b797ed2339315f59348a8f27f7983c14c268b732c053f12ef36dd985df16')


package() {
	cd "${srcdir}/${_appname^}-${pkgver}-${CARCH}/" || exit

	install -Dm755 ${_appname} -t "${pkgdir}/usr/bin/"

	install -Dm644 usr/share/applications/*.desktop -t "${pkgdir}/usr/share/applications/"

	for size in 16 24 32 48 64 128 256 512; do
		install -Dm644 usr/share/icons/hicolor/${size}x${size}/apps/*.png -t "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/"
	done

	install -Dm644 usr/share/icons/hicolor/scalable/apps/*.svg -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"
	install -Dm644 usr/share/icons/hicolor/symbolic/apps/*.svg -t "${pkgdir}/usr/share/icons/hicolor/symbolic/apps/"

	install -Dm644 ../README-${pkgver}.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 usr/share/doc/${_appname}/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
