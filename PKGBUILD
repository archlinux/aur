# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=tuna4ll
_gitname=votty
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A GPU terminal where every workspace is a node on a canvas, built for running coding agents side by side"

pkgver=0.2.0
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

depends=('glibc' 'glfw' 'harfbuzz' 'fontconfig')

options=('!strip')

source=("ICON-${pkgver}.png::${_ghurlraw}/assets/votty.png"
        "LICENSE-${pkgver}::${_ghurlraw}/LICENSE"
        "${_appname}.desktop")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
sha256sums=('a77981adb2c5d555e519db4f9aff03877b4b99b6649d937b13b2d1e6c1051342'
            'e57f1c320b8cf8798a7d2ff83a6f9e06a33a03585f6e065fea97f1d86db84052'
            '34665cbafd2a6cc642a22ab9d1d98df2747ab06c8717a68e40443fc62594c902')
sha256sums_x86_64=('aeaaea6645066d8a30c62dd1fc7dc71893d46c1d7a654707696b16234adaf0da')


package() {
	cd "${srcdir}/${_appname}/" || exit

	install -Dm755 "${_appname}" -t "${pkgdir}/usr/bin/"

	install -Dm644 "../${_appname}.desktop" "${pkgdir}/usr/share/applications/${_appname}.desktop"

	install -Dm644 "../ICON-${pkgver}.png" "${pkgdir}/usr/share/icons/${_appname}.png"

	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "../LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
