# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=rosier
_appname=rosier
pkgname=${_gitname}-bin
pkgdesc="Fast viewer for huge folders of pictures, videos, comics and manga. Watch up to four at once"

pkgver=0.20.0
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
sha256sums=('42ffd231299ccfa08f473f1ab3e4c15c1a61a60cefc373bfea46985761f212d9'
            'bdab6996de3a070196851e7a72d4954234a95d01925d09973bbea63c45aa14fa'
            '1c0888d8434e8fa196f577b2ee2d6bdc6ed7fed58b2f8ed980505c302b72cd8b')
sha256sums_x86_64=('66b142c50e51ff0be7ca6dae61ace08a3023230df44496454bf724f9f069155d')
sha256sums_aarch64=('64d05b11ef3d0868519d381d3b254e4990457f78fe088e6f025d5d50c79e8336')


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
