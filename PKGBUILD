# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=allisonhere
_gitname=assho
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A fast, beautiful TUI for managing and connecting to your SSH hosts"

pkgver=0.3.0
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
sha256sums=('8a6942003d1bb7c9851bc11cff3ba0bd5e6406e12622fe2e7d8699e7a737182e')
sha256sums_x86_64=('5a43f13e44afaa266366c632dc718a14b35a74a76eeebc0854fa40576878675b')
sha256sums_aarch64=('4b836326f680a193b5672eef241daa8db7695a85f4187b4a641ebf7a9b713ef2')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
