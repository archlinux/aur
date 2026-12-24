# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=tigerlang
_gitname=huntclaw
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="A very fast find-and-replace utility"

pkgver=1.3.2
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('Apache-2.0')

provides=("${_appname}")

makedepends=('anyzig')

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/archive/${_gitversion}.tar.gz")
sha256sums_x86_64=('99fce0558ba905ff6ae3e58849a828d6dc574ccb1a0897bf728440d49bec526d')


_zig_build_command='anyzig 0.16.0'

build() {
	cd "${srcdir}/${_appname}-${pkgver}" || exit

	${_zig_build_command} build --release=fast --prefix "outputs" --cache-dir "zig-cache"
}

package() {
	cd "${srcdir}/${_appname}-${pkgver}" || exit

	install -Dm755 "outputs/bin/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
