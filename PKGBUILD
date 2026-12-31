# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=javicordero
_gitname=capturador
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Screenshot app: in-session screenshots, with scrolling and much more"

pkgver=1.1.2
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
sha256sums=('8f52237636ed2a1a1f2e7feb6ad167f9cb68b5735cf29500b5c45ab6e14df6ab')
sha256sums_x86_64=('dc1e34047e42bc3bd369904c0c2f80a1502ee437e3f47aa536715eb80801b845')


package() {
	cd "${srcdir}/${_appname^}-${pkgver}-${CARCH}/" || exit

	install -Dm755 ${_appname} -t "${pkgdir}/usr/bin/"

	install -Dm644 usr/share/applications/*.desktop -t "${pkgdir}/usr/share/applications/"

	for size in 16 24 32 48 64 128 256 512; do
		install -Dm644 usr/share/icons/hicolor/${size}x${size}/apps/*.png -t "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/"
	done

	install -Dm644 usr/share/icons/hicolor/scalable/apps/*.svg -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"

	install -Dm644 usr/share/metainfo/*.xml -t "${pkgdir}/usr/share/metainfo/"

	install -Dm644 ../README-${pkgver}.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 usr/share/doc/${_appname}/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
