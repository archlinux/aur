# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=leohenon
_gitname=opengh
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A terminal app for GitHub that feels like opening a repo in your browser"

pkgver=0.0.3
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-x64' 'linux-arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source=("README-${pkgver}.md::${_ghurlraw}/README.md")
source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${_barch[1]}.tar.gz")
sha256sums=('4f043e353f53d4a19f9e056280765bdc1b6d76761b5f0c5f8755e4dd39ca356e')
sha256sums_x86_64=('d0a18d75dc2d187fa326ceebdaa8d880a15852bb9e7e5f7ae52853172ed1c481')
sha256sums_aarch64=('c271379d22456756cd01f3c8f9a8bc65214060f936693ef8365518070876159b')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${_appname}-${_CARCH}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "../README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "THIRD-PARTY-NOTICES.md" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
