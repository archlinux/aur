# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=allisonhere
_gitname=assho
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A fast, beautiful TUI for managing and connecting to your SSH hosts"

pkgver=0.2.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-amd64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('openssh')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}")
sha256sums=('6515bc05d3be81f2dbde8a69be2b73309bb97186b85f007564cbca5256b442e8')
sha256sums_x86_64=('ce5fbe8e5d58709c4447fe8a8ef0c951afc9208800e78df2e19320ee51bcae40')
sha256sums_aarch64=('8119e7f7dc05e67e779cffc4c635fdd6c28d56d2bf70ea9ebcddf9baa0c1b98a')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
