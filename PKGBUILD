# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=alaleks
_gitname=zpeek
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A lightweight database TUI written in Zig for PostgreSQL, MySQL, SQLite, and ClickHouse"

pkgver=0.0.31
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x86_64' 'linux-aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}.tar.gz")
sha256sums=('cb5a6e3c9b83849e0f0dd1583455498a77cd7dba05c681e0edb52dc0590c40c2'
            'b916913284794278914863eb02193f92c57c03ca0bb357c6aed68d82dbfdef44')
sha256sums_x86_64=('950d6e910ef58a46124fe846d4d0d664f3d986403cf7fb9c8abfad573a5cffd5')
sha256sums_aarch64=('b55a86dcaa38a40ad6915ec77c59460ca56a913735babfe01531cd0d82bca87f')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
