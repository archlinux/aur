# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=jonathanobino
pkgname=prettygit
pkgver=1.3.1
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
sha256sums=('120228c1fed2fcbf93658b953685058d4f23b0c69db12c95ccfe07d898e088d4')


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
