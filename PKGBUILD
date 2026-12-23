# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=MichaelMure
_gitname=mdr
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A standalone Markdown renderer for the terminal."

pkgver=0.3.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'i686' 'aarch64')
_barch=('linux_amd64' 'linux_386' 'linux_arm')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

depends=('glibc')
provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}_${_barch[0]}")
source_i686=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}_${_barch[1]}")
source_aarch64=("${_appname}-${arch[2]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}_${_barch[2]}")
sha256sums=('a2b8806939f8c9af6a37e57448860bb33f09a8c8dc488a6b69d60be9920985cf'
            '2d284c3a12c6712c91d8a52d7b5b2895419936c9618c9249ec8dabab7ec6d682')
sha256sums_x86_64=('dcf7a012710ccf7181a55bae4da93140993b357e85c2e91620e49cc0938d334e')
sha256sums_i686=('18dfdd30b5dae9bb20fe7dc41c8a68af7a3fc1a006cf1f06225fb2e4d53aaf44')
sha256sums_aarch64=('0a9cce7c92b9486d32a2d071e14b17000a0162500315980720ba91fa0041ea07')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
