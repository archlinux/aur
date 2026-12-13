# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=rkriad585
_gitname=LineSolv
_appname=${_gitname,,}
pkgname=${_appname}-bin
pkgdesc="Cross-platform desktop natural-language calculator"

pkgver=0.17.0
pkgrel=1
_gitversion=${pkgver}

arch=('x86_64')
_barch=('linux-amd64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'glib2' 'gtk3' 'gdk-pixbuf2' 'libsoup3' 'webkit2gtk-4.1')

options=('!strip')

source=("USER_GUIDE-${pkgver}.md::${_ghurlraw}/docs/user-guide.md"
		"README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.deb::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[0]}.deb")
sha256sums=('3b5d31429ab6b8877f4ace4a544c81971fc106216912ac7e3f4415a98c4e6288'
            '0b9b591bf03b40065ed34823b9d57592a99d817f7b4c24db74b387c92cda5d40'
            '95ae09e9bce7ba6ab8e839a4c218a8fb7a92b6b188a1870f6a1fdc6d7e3e264a')
sha256sums_x86_64=('55426d9d75a1cd3aecc63aec0434f35e797b5fc3a6654b203c9fbdf488990596')


package() {
	cd "${srcdir}/" || exit

	tar --no-same-owner --no-same-permissions -xf "data.tar.zst" -C "${pkgdir}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "USER_GUIDE-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/USER_GUIDE.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
