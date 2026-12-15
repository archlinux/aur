# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=MrDaveun
_gitname=Rusys
_appname=${_gitname,,}
pkgname=${_appname}-bin
pkgdesc="A Rust TUI tool for monitoring system, hardware, and network information using ratatui and sysinfo"

pkgver=0.4.2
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
sha256sums=('270665b83c0130e28daf0284bd7760b707b06d9ad7faf0a5ac2d7440bcb9ffc3'
            'e6e53364cccf0446d91740e4afc9484fe9f84dc2165a7a92bb51a825ca96267d')
sha256sums_x86_64=('e0188f835f9ee5eaddda0c6a4c8e90a58c6b0c94628a2b913f41af77a1d8d1cf')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
