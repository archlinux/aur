# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_appname=gusco
pkgname=${_appname}-bin
pkgdesc="An opinionated, orthodox file manager distilled from Commanders past, written in pure Go"

pkgver=1.10.5
pkgrel=1

arch=('x86_64' 'aarch64')
_barch=('linux-amd64' 'linux-arm64')

url="https://intestinate.com/gusco/"

license=('GPL-3.0')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::https://gitlab.com/intestinate/gusco/-/releases/v${pkgver}/downloads/${_appname}-${pkgver}-${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::https://gitlab.com/intestinate/gusco/-/releases/v${pkgver}/downloads/${_appname}-${pkgver}-${_barch[1]}.tar.gz")
sha256sums_x86_64=('e77a5da549a12c64053abf0f6942a7a99d2ab55a0acdad0ca52131fc951115be')
sha256sums_aarch64=('5ca017f7cf3cb5c91f41b6e4fc83713c0b676bca01f0ee15c494d40cabb5cb47')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;
esac

package() {
	cd "${srcdir}/${_appname}-${pkgver}-${_CARCH}/" || exit

	install -Dm755 ${_appname} -t "${pkgdir}/usr/bin/"

	install -Dm644 *.md -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 COPYING "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
