# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=leohenon
_gitname=opengh
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A terminal app for GitHub that feels like opening a repo in your browser"

pkgver=0.0.2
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
sha256sums=('ebdf7f54f2a527f1a55b382af542ef48d7144661f6f33266b8bb5a6e6282a5fe')
sha256sums_x86_64=('9515a11885fde2a4af4aa37db3e1915d4be400a7e6f3937fcdd8343d5c1def20')
sha256sums_aarch64=('65564ea18d93ee1c421a10045903f8a1ab1b0cf7e8dde0638dfadab591048845')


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
