# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=Razee4315
_gitname=Paperling
_appname=${_gitname,,}
pkgname=${_appname}-bin
pkgdesc="A minimal, distraction-free markdown editor"

pkgver=1.5.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('amd64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")
conflicts=("${_appname}")
depends=('glibc' 'libgcc' 'glib2' 'gtk3' 'dbus' 'libsoup3' 'cairo' 'gdk-pixbuf2' 'webkit2gtk-4.1' 'hicolor-icon-theme')

options=(!strip)

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.deb::${_ghurl}/releases/download/${_gitversion}/${_gitname}_${pkgver}_${_barch[0]}.deb")
sha256sums=('923c6f0f2b0345fa109d792eece5ff8948dc0c36c769ea0d5f41d6cd66c1e8e0'
            'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('d75759ed178aae1e01a16ef4b4284d517cc52468b3d7ac58af85a27cef54d9c7')


package() {
	cd "${pkgdir}" || exit

	# this extracts all into the pkgdir
	tar -xf "${srcdir}/data.tar.gz"

	_desktop="${pkgdir}/usr/share/applications/${_gitname}.desktop"
	sed -e "s|Comment=A Tauri App|Comment=${pkgdesc}|g" -i "${_desktop}"
	mv "${_desktop}" "${_desktop%/*}/$(basename "${_desktop,,}")"

	install -Dm644 "${srcdir}/README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
