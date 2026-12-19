# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appauthor=takashialpha
_appname=swagsh
pkgname=${_appname}-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="A fast, minimal, modern Linux shell. Named after swag, slang for stylish flair."
arch=('x86_64')
url="https://github.com/${_appauthor}/${_appname}"
_urlraw="https://raw.githubusercontent.com/${_appauthor}/${_appname}/v${pkgver//_/-}"
license=('GPL-3.0-or-later')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

install=${_appname}.install

source=("README-${pkgver}.md::${_urlraw}/README.md"
        "LICENSE-${pkgver}::${_urlraw}/LICENSE")
source_x86_64=("${pkgname}-${arch[0]}-${pkgver}.tgz::${url}/releases/download/v${pkgver}/${_appname}-v${pkgver}-${arch[0]}-linux.tar.gz")
sha256sums=('400124484bf59675c16c69ede0259b74a0c54ce7cfc3998882cb4dcb3ed7c86e'
            '57cc106ace991803e3788ffb7027a82545d8ea04c8ad7a37d42a4292532a692c')
sha256sums_x86_64=('4485874a42a9931ce02ac6779a1e9ab46d7956b23b94d6759d376017b8d83257')

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-unknown-linux-gnu" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
