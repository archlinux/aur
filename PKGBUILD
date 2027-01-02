# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=amir20
_pkgname=dtop
pkgname=${_pkgname}-bin
pkgdesc="Terminal dashboard for Docker"

pkgver=0.12.0
pkgrel=1
_pkgvername=v${pkgver}

license=('MIT')
arch=('x86_64' 'aarch64' 'armv7h')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu' 'armv7-unknown-linux-gnueabihf')

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${_pkgvername}"

provides=("${_pkgname}")
conflicts=("${_pkgname}")
depends=('glibc' 'libgcc')

options=('!strip')

source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[0]}.tar.gz")
source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[1]}.tar.gz")
source_armv7h=("${_pkgname}-${arch[2]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[2]}.tar.gz")
sha256sums_x86_64=('ac6ff60cb14840200d3e4e976aec9635e3adb68edd6bc597f79625c539d63bef')
sha256sums_aarch64=('0dc242126f4afde81b732ea94baf7de694da8297432aac147778b865d6b84fa4')
sha256sums_armv7h=('796077ff3905a90a6739d12f1ed2d076445532ded9843579fbc34f1a621512b2')


case ${CARCH} in
	${arch[0]})
		_CARCH=${_barch[0]}
	;;

	${arch[1]})
		_CARCH=${_barch[1]}
	;;

	${arch[2]})
		_CARCH=${_barch[2]}
	;;
esac

package() {
	cd "${srcdir}/${_pkgname}-${_CARCH}/" || exit

	install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
