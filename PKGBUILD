# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_packagename=VeloxDB
_gitauthor=veloxbase
_gitname=veloxdb
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A fast, memory-efficient, developer-focused desktop SQL client"

pkgver=0.5.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('amd64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url="https://veloxdb.dev/"

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")
depends=('glibc' 'libgcc' 'glib2' 'cairo' 'libsoup3' 'zlib' 'gtk3' 'gdk-pixbuf2' 'dbus' 'webkit2gtk-4.1' 'hicolor-icon-theme')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.deb::${_ghurl}/releases/download/${_gitversion}/${_gitname}_${pkgver}_${_barch[0]}.deb")
sha256sums=('e0197e4553f44f6271fdb8e16a04e0b1108f0714bafea689a8d2c94a318f1a0f'
            '51c7b772f15a83ac914c7c506fb6efa05b19ec0f340f9c1b5ef67fbaa4317e56')
sha256sums_x86_64=('9da6d9dfc490f7178107fab8badaedd21ba80d34f0239f0c47928a39319d1cbf')


package() {
	cd "${pkgdir}/" || exit

	tar -xf "${srcdir}/data.tar.gz"

	sed -e "s|Categories=|Categories=Development;|g" -e "s|Name=.*|Name=${_packagename}|g" -i "${pkgdir}/usr/share/applications/${_appname}.desktop"

	install -Dm644 "${srcdir}/README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
