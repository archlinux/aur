# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=sunshine-syz
_gitname=comic-caret

_fontname=ComicCaret
_nerdfontname=ComicCaretNerdFont

pkgbase=${_gitname}
pkgname=(ttf-${_gitname} ttf-${_gitname}-nerd otf-${_gitname} otf-${_gitname}-nerd)
pkgdesc="A hand-drawn monospaced font for code and terminals, derived from Comic Shanns Mono"

pkgver=2.9
pkgrel=2
_gitversion=v${pkgver}

arch=('any')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${pkgbase}")

options=('!strip')

source=("${_ghurl}/releases/download/${_gitversion}/${_fontname}-${pkgver}.zip"
		"${_ghurl}/releases/download/${_gitversion}/${_nerdfontname}-${pkgver}.zip")
sha256sums=('c2aa6a140e05777ed1f89ffe2ba1f00bcd777ec14cc75fd4cc4333c55ee59c8c'
            '9d45128c484d970e96fa2baffb1cd6b8ed8ecee263f1f0f650f91bbd7db86dda')


package_ttf-comic-caret() {
	cd "${srcdir}/" || exit

	pkgdesc+=' (TTF)'

	install -Dm644 ${_fontname}-*.ttf -t "${pkgdir}/usr/share/fonts/TTF/"

	install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 ICON-LICENSES.txt "${pkgdir}/usr/share/licenses/${pkgname}/ICON-LICENSES"
}

package_ttf-comic-caret-nerd() {
	cd "${srcdir}/" || exit

	pkgdesc+=' (TTF) (Nerd)'

	install -Dm644 ${_nerdfontname}-*.ttf -t "${pkgdir}/usr/share/fonts/TTF/"

	install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 ICON-LICENSES.txt "${pkgdir}/usr/share/licenses/${pkgname}/ICON-LICENSES"
}

package_otf-comic-caret() {
	cd "${srcdir}/" || exit

	pkgdesc+=' (OTF)'

	install -Dm644 ${_fontname}-*.otf -t "${pkgdir}/usr/share/fonts/OTF/"

	install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 ICON-LICENSES.txt "${pkgdir}/usr/share/licenses/${pkgname}/ICON-LICENSES"
}

package_otf-comic-caret-nerd() {
	cd "${srcdir}/" || exit

	pkgdesc+=' (OTF) (Nerd)'

	install -Dm644 ${_nerdfontname}-*.otf -t "${pkgdir}/usr/share/fonts/OTF/"

	install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 ICON-LICENSES.txt "${pkgdir}/usr/share/licenses/${pkgname}/ICON-LICENSES"
}
