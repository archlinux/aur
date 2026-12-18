# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=MrDaveun
_gitname=Rusys
_appname=${_gitname,,}
pkgname=${_appname}-bin
pkgdesc="A Rust TUI tool for monitoring system, hardware, and network information using ratatui and sysinfo"

pkgver=0.5.1
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('linux-x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
sha256sums=('3a141a77a6375d05802e2414ecd62223fc67e40794e141d7c6bfc9b0f9d314e7'
            'e6e53364cccf0446d91740e4afc9484fe9f84dc2165a7a92bb51a825ca96267d')
sha256sums_x86_64=('41b6d2e5f803bec23c38513163148bf829fa6175ba7dd8190648d165fc6b214e')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
