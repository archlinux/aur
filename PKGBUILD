# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=rosier
_appname=rosier
pkgname=${_gitname}-bin
pkgdesc="Fast viewer for huge folders of pictures, videos, comics and manga. Watch up to four at once"

pkgver=0.28.0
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
sha256sums=('aa57308e86d2fe4c8b21f9240c74537659552d49c934b3ab402b7f8fc04b8578'
            '827babde2e572d91da742362a74fc10a00f78a8e5b3d25f162538cd34acd81e1'
            '1c0888d8434e8fa196f577b2ee2d6bdc6ed7fed58b2f8ed980505c302b72cd8b')
sha256sums_x86_64=('9f1d9e5ba48f40ec2181205d780f326551d2c3c7a6235f2ee82f5662a595bd08')
sha256sums_aarch64=('7554da0fba526d573d6196ba0e357d9fee3cc9b299436e76834688581e1312a3')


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
