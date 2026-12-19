# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=tigerlang
_gitname=huntclaw
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="A very fast find-and-replace utility"

pkgver=1.2.1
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
sha256sums_x86_64=('8173116d5c9a1d13c0996f5f798d9ecca513987e91ff963bd3b526b86d5f96b3')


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
