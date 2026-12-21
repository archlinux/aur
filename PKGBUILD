# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appauthor=takashialpha
_appname=swagsh
pkgname=${_appname}-bin
pkgver=1.0.1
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
sha256sums=('9c6f07f71f568ad20f5044c24502789f22add3b46b35b409d55d6fd6da23570e'
            '57cc106ace991803e3788ffb7027a82545d8ea04c8ad7a37d42a4292532a692c')
sha256sums_x86_64=('5159f0e1b4c40bdc2d29894c8783de5a816a63b547836cf27b888c9c6290d371')

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-unknown-linux-gnu" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
