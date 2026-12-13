# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=appliedsyntax
_gitname=reckon
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Natural-language calculator for macOS, Windows, Linux, iOS and Android"

pkgver=0.6.0
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64')
_barch=('linux-x86_64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}"{,-app})
conflicts=("${pkgname%-bin}")

depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11')

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_appname}-${pkgver}-${_barch[0]}.tar.gz")
sha256sums_x86_64=('909a3fce656be84e6b2e9c93e6981968ff26e1144eda84a50ecc182652645e21')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;
esac

package() {
	cd "${srcdir}/${_appname}-${pkgver}-${_CARCH}/" || exit

	install -Dm755 bin/* -t "${pkgdir}/usr/bin/"

	install -Dm644 share/applications/*.desktop -t "${pkgdir}/usr/share/applications/"

	install -Dm644 share/icons/hicolor/256x256/apps/*.png -t "${pkgdir}/usr/share/icons/hicolor/256x256/apps/"

	install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 share/doc/reckon/* -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
