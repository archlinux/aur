# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=AlexAvilov
_gitname=diurnal
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A simple terminal RSS reader for macOS and Linux with illustrated headlines, a clean article view and a local reading list"

pkgver=0.2.0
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
sha256sums=('411484a87bd693a0cfb6f8535899175df3d4173556a012a8968ef9712c213a1d'
            'a0fe8cd1b867b13cc3e87978025c86e1cf91e7cf04907092982d21674b9f0d32')
sha256sums_x86_64=('fb8e4bddcbbfb944c8b819b6c5440a5c2c12f456512099ec2f1b6ad9247d51e8')
sha256sums_aarch64=('078a5ac10e251185c8d1b439b261d51ae69013a32a3e0bc316c120727434a909')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
