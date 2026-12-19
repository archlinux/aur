# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=leohenon
_gitname=opengh
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A terminal app for GitHub that feels like opening a repo in your browser"

pkgver=0.0.4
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
sha256sums=('56823c7e37d13cc4abfa5e23f01a27ad38ef1a4701fa1b74047ee336ee436134')
sha256sums_x86_64=('63582248ff64e312047956ad76a15b93310acdf07cd0f9d797d2c48dbf4650f2')
sha256sums_aarch64=('1720d985dea64f4aac50479c718ca544876dee5021b41d13101b673d0c4a3915')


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
