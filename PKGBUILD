# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=javicordero
_gitname=cajonera
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="My file explorer: fast, lightweight and modern"

pkgver=0.13.2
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
sha256sums=('6358b750237ad9be8462622dd943fa116fc8fe7aba3ae094e7cfc0910736746c')
sha256sums_x86_64=('6493e910d36f8b9286ee1f02d5a85651f53dcdd0abd9708047b2039d7b37002e')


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
