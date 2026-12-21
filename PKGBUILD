# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=behnamazimi
_gitname=samecmd
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Gives every project the same short terminal commands (dev, build, test, etc.) regardless of the tooling underneath"

pkgver=0.4.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md" "LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('79c1e66967c33cce98b4a5c04991e64685ee83fb35bef2e4313390c9cc2cb425'
            '276bb3fb5df710c40c2eb702b305f900df51fb16e9b8ca668a4c78b7e4ba696b')
sha256sums_x86_64=('206953a0efc21fa77ed53b2ffde0da5bd15b3a5a3eb9c3f59433e95494b0374b')
sha256sums_aarch64=('2c9828fd57cd7912c08281285399e518a60f51be71fbcd01613c920b457006b3')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
