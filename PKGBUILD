# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Amolith <amolith@secluded.site>

_gitauthor=KnorrFG
_gitname=dotree
_appname=${_gitname}
_execname=dt
pkgname=${_appname}-bin
pkgdesc="A small, interactive command runner"

pkgver=0.8.2
pkgrel=1
_gitversion=${pkgver}

arch=('x86_64')
_barch=('linux-x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0')

provides=("${_execname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md"
		"LICENSE-${pkgver}::${_ghurlraw}/LICENSE")
source_x86_64=("${_execname}-${arch[0]}-${pkgver}::${_ghurl}/releases/download/${_gitversion}/${_execname}")
sha256sums=('340c37cf99f03a6c450b739a38ca26d9d005108bc3fb8fa95e48eb3ad93916b3'
            '3972dc9744f6499f0f9b2dbf76696f2ae7ad8af9b23dde66d6af86c9dfb36986')
sha256sums_x86_64=('d5cbb5a2f0f2ec7062c434bf10a80e56505a478abfdd94b8f39d23eb81b6b03f')


package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_execname}-${arch[0]}-${pkgver}" "${pkgdir}/usr/bin/${_execname}"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
