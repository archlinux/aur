# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=alaleks
_gitname=zpeek
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A lightweight database TUI written in Zig for PostgreSQL, MySQL, SQLite, and ClickHouse"

pkgver=0.0.32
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
sha256sums=('a959e201a5328178068a165b269ec0beef1d816fb9cd326a616e681a4fbf2dde'
            'b916913284794278914863eb02193f92c57c03ca0bb357c6aed68d82dbfdef44')
sha256sums_x86_64=('4b5a3844456c3d87a1eb5b3c1cb93a450d809c2f09e37cd001915dfbb04f141c')
sha256sums_aarch64=('7ecc1b5ee6536531b2f3c56a37ca952b0cbd73ed0fce5eee84780439c0a1c0d0')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
