# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=paulrobello
_pkgname=par-fractal
pkgname=${_pkgname}-bin
pkgdesc="Cross-platform GPU-accelerated fractal renderer built with Rust and WebGPU"

pkgver=0.11.0
pkgrel=1
_pkgvername=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${_pkgvername}"

license=('MIT')

provides=("${_pkgname}")
conflicts=("${_pkgname}")
depends=('glibc' 'libgcc')

source=("${_pkgname}.desktop"
		"ICON-${pkgver}.png::${_urlraw}/web/icons/mstile-150x150.png"
		"README-${pkgver}.md::${_urlraw}/README.md"
		"LICENSE-${pkgver}::${_urlraw}/LICENSE")
source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[0]}")
source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[1]}")
sha256sums=('c11bcc47bd001ee68144fc97d1a6812d7b62d4d01798e2f6e787a6f8e98bba8d'
            '7f951272ea9e210bff0ad22095ef3761f5973a98a0e08a54744100da427df891'
            'c8083d1a72b51ab82b69bedd6e0bfdfcdaac8a823f55f9873d48adf2b5a83698'
            '7517f84253241eb992f31ea2fb3cfe12a1dad6acfd5a0884f98506f5dfc9f75b')
sha256sums_x86_64=('77e5528c6792bd5619e3b23484da718c90ca6a85839f56effa08337d75690731')
sha256sums_aarch64=('e9fdc9c13eea32d5898d9d12ab92688711da720ec9d5685ffe2572ccdc045c53')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_pkgname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_pkgname}"

	install -Dm644 "${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"

	install -Dm644 "ICON-${pkgver}.png" "${pkgdir}/usr/share/icons/${_pkgname}.png"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
