# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=javicordero
_gitname=cajonera
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="My file explorer: fast, lightweight and modern"

pkgver=0.7.2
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
sha256sums=('009bf81b017c022bb9a96e12200c3eec669f0990cc41f93ee2e30c82a07a0217')
sha256sums_x86_64=('c94ff7f7610299df34320fab6bc7cb0e2cd124cacc82d15a54b55fba84f0a35a')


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
