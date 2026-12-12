# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=polblancoo
_gitname=tubetui
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="YouTube — and your own videos and music — in the terminal"

pkgver=0.13.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('x86_64-linux')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('AGPL-3.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

options=('!strip')

source=("LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('724e5eb7693cc90023843689f250ef8ca9e2eb7074d14bf487e94d3fd3787933')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "${_appname}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
