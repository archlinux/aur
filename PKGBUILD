# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=Fast-Text-editor
_gitname=Fast-text-editor
_appname=${_gitname,}
pkgname=${_appname}-bin
pkgdesc="A fast customised text editor in rust"

pkgver=0.9.2
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc')

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname%-editor}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname%-editor}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('215d3fb5d55abaea72f7dc7202729968d1ed7ababf93e7acfdb22cb6c04d3a2b')
sha256sums_aarch64=('7bb40358dbbb3edbd74b7da08c70683dd9e13421bb7ece4c62e6cd40152eaed5')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${_appname%-editor}-${_CARCH}/" || exit

	install -Dm755 "fast-text-gui" "${pkgdir}/usr/bin/fast-text-gui"
	install -Dm755 "fast-text" "${pkgdir}/usr/bin/fast-text"
	install -Dm755 "textwrite" "${pkgdir}/usr/bin/text-write"
	# install -Dm755 "ft" "${pkgdir}/usr/bin/ft"
	# install -Dm755 "tw" "${pkgdir}/usr/bin/tw"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
