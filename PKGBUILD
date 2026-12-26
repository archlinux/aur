# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=rosier
_appname=rosier
pkgname=${_gitname}-bin
pkgdesc="Fast viewer for huge folders of pictures, videos, comics and manga. Watch up to four at once"

pkgver=0.22.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'hicolor-icon-theme')

_pkgsrc="${_gitname}-${_gitversion}"

source=("${_pkgsrc}-checksums.txt::${url}/releases/download/${_gitversion}/checksums.txt"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_pkgsrc}-${arch[0]}.deb::${url}/releases/download/${_gitversion}/${_pkgsrc}-${_barch[0]}.deb")
source_aarch64=("${_pkgsrc}-${arch[1]}.deb::${url}/releases/download/${_gitversion}/${_pkgsrc}-${_barch[1]}.deb")
sha256sums=('cc65548acfafff656cef5a0986b55c3a3d1bb49f17c73e1bece6cfd7c56147e8'
            '5a52da840e472f72bebd8ea03b17b2f3f74837aef67fed3d576352e74604e326'
            '1c0888d8434e8fa196f577b2ee2d6bdc6ed7fed58b2f8ed980505c302b72cd8b')
sha256sums_x86_64=('d6c270f58790e424e0cff5bb00df1b0acd4e2245cd427199d5ddf1d5cde43e14')
sha256sums_aarch64=('cca1d65bcc2d4938fe77cdc6eb60d4e442dbd34ce7e8c3550ec41a93e1c161d4')


verify() {
	cp "${_pkgsrc}-checksums.txt" "checksums.txt"
	sed -n \
		-e "/${_pkgsrc}-${_barch[0]}.deb/{s//${_pkgsrc}-${arch[0]}.deb/g;p;}" \
		-e "/${_pkgsrc}-${_barch[1]}.deb/{s//${_pkgsrc}-${arch[1]}.deb/g;p;}" \
		-i "checksums.txt"

	sha256sum -c --ignore-missing "checksums.txt"
}

package() {
	cd "${pkgdir}/" || exit

	# this extracts all into the pkgdir
	tar -xf "${srcdir}/data.tar.xz" --exclude="usr/share/doc"

	install -Dm644 "${srcdir}/README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
