# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=jonathanobino
pkgname=prettygit
pkgver=1.0.1
pkgrel=1
pkgdesc="Lightweight, read-only Git TUI with interactive commit history, status and syntax-highlighted diffs"

arch=('x86_64')
license=('MIT')
url="https://github.com/${pkgauthor}/${pkgname}"

provides=("${pkgname}")

makedepends=('make' 'gcc')
depends=('ncurses' 'git')

options=('!lto' '!strip')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('110abdb7d9c896bdca015ca9569c0f307bccbfb4a64d685f0bdb7175e951134e')


build() {
	cd "${pkgname}-${pkgver}" || exit

	make release
}

# check() {
# 	cd "${pkgname}-${pkgver}" || exit
#
# 	make test
# }

package() {
	cd "${pkgname}-${pkgver}" || exit

	make DESTDIR="${pkgdir}" install PREFIX="/usr"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
