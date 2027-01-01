# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=upstat-io
_gitname=ori-term
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="A terminal emulator written in Rust for Linux, Windows and MacOS, with tabs, splits, floating panes and background sessions."

pkgver=0.12.2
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

depends=('glibc' 'libgcc' 'hicolor-icon-theme')

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[0]}.tar.gz")
sha256sums_x86_64=('8ba3a9fe9744bdf213764594921e62af3fb5b10c82f72db564b0b2b7990206e2')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;
esac

package() {
	cd "${srcdir}/${_appname}-${pkgver}-${_CARCH}/" || exit

	install -dm755 "${_appname}" "${pkgdir}/usr/"

	cp -rfa "bin" "share" "${pkgdir}/usr/"

	mv "${pkgdir}/usr/share/licenses/${_appname}" "${pkgdir}/usr/share/licenses/${pkgname}"
}
