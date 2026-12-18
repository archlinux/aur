# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=Quigleybits
_gitname=frn
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Fast, security-first Linux terminal file browser, editor, and sandboxed git UI"

pkgver=0.1.7
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('x86_64-linux-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}-${_gitversion}-${_barch[0]}.tar.gz")
sha256sums_x86_64=('5002902094577e4954115d5d08783feacf5914052fd5e58039f0c2df6b2ca6e9')



case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

prepare() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

	sed -e "s/^f() {/function ${_appname}() {/" -i "${_appname}-cd.sh"
}

package() {
	cd "${srcdir}/${_gitname}-${_gitversion}-${_CARCH}/" || exit

	install -Dm755 "${_appname}" -t "${pkgdir}/usr/bin/"

	install -Dm755 "${_appname}-cd.sh" -t "${pkgdir}/usr/share/${_appname}/"

	install -Dm644 "${_appname}.desktop" -t "${pkgdir}/usr/share/applications/"

	install -Dm644 "${_appname}.svg" -t "${pkgdir}/usr/share/icons/hicolor/scalable/apps/"

	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
