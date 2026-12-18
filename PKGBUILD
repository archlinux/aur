# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=jonathanobino
pkgname=prettygit
pkgver=0.9.4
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
sha256sums=('fb81e74575024872acfe3402d225c600d3577deaf48a2a73e5c71b0cd69b9423')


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
