# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=rosier
_appname=rosier
pkgname=${_gitname}-bin
pkgdesc="Fast viewer for huge folders of pictures, videos, comics and manga. Watch up to four at once"

pkgver=0.27.0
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
sha256sums=('964fa0181c6e9d538ca85076675ef5cd14fbca214f1198879a2a8f6bbe04dd68'
            '02ea53d2ec7ef643238dce06397f89664cc925359ca619491fc70a4e784bf178'
            '1c0888d8434e8fa196f577b2ee2d6bdc6ed7fed58b2f8ed980505c302b72cd8b')
sha256sums_x86_64=('2d4493a86867fe09fd0e10e1000198f919ade5868f7dacfa45b875d83495b6fc')
sha256sums_aarch64=('9a970ac703d3152af4a107f35c56a0603f62e754ae097d46e84d760a11429426')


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
