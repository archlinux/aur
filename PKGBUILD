# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=AlexAvilov
_gitname=diurnal
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A simple terminal RSS reader for macOS and Linux with illustrated headlines, a clean article view and a local reading list"

pkgver=0.3.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('bcd1914f7f383ae7a69f843fe0f4e288e91faf3d48087d4a6ac12b1cb85b3dad'
            'a0fe8cd1b867b13cc3e87978025c86e1cf91e7cf04907092982d21674b9f0d32')
sha256sums_x86_64=('88d91fb787cb4f3265980bd0c46a5492435d1c2d822c5236a37ae5dce22161de')
sha256sums_aarch64=('d1c63cea5e75dc25490b3095d83de262478f4b78e810920eba54819abccfee78')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
