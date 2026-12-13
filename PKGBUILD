# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=behnamazimi
_gitname=samecmd
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Gives every project the same short terminal commands (dev, build, test, etc.) regardless of the tooling underneath"

pkgver=0.3.0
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
sha256sums=('e6e6e18421d2ab469ace5b6c1d301d26dd710e4dfcd004563b0e89a849444e50'
            '276bb3fb5df710c40c2eb702b305f900df51fb16e9b8ca668a4c78b7e4ba696b')
sha256sums_x86_64=('11f7788b49b71ac1aff630ef39f60cea1448e549855f3565218892052cc31118')
sha256sums_aarch64=('4937d974a6b7f76c3c38e27fb9a2be890efb9895db5baa5342ec36875a5fbf9e')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
