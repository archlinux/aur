# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=nao1215
_gitname=rosier
_appname=rosier
pkgname=${_gitname}-bin
pkgdesc="Fast viewer for huge folders of pictures, videos, comics and manga. Watch up to four at once"

pkgver=0.19.0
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
sha256sums=('d96ae04cc5c737c563dc0b629ec9e9ddf9a2d643368469c167f55b8ed56f9807'
            '91e05e8b2385c12084f2558784ee020054ed07dffdb9c21899883c0f455d25fc'
            '1c0888d8434e8fa196f577b2ee2d6bdc6ed7fed58b2f8ed980505c302b72cd8b')
sha256sums_x86_64=('8843bee84157d57e6df3d9c3a11472bc56536f0a4712a7d7c9ba59fc3e46aa5c')
sha256sums_aarch64=('703de22a955f3724cb933dfa04d2f5b580fe06f7b45bd46e8a8e98f641c5c91c')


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
