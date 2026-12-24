# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=amir20
_pkgname=dtop
pkgname=${_pkgname}-bin
pkgdesc="Terminal dashboard for Docker"

pkgver=0.11.5
pkgrel=1
_pkgvername=v${pkgver}

license=('MIT')
arch=('x86_64' 'aarch64' 'armv7h')
_barch=('x86_64-unknown-linux-gnu' 'aarch64-unknown-linux-gnu' 'armv7-unknown-linux-gnueabihf')

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${_pkgvername}"

provides=("${_pkgname}")
conflicts=("${_pkgname}")
depends=('glibc' 'gcc-libs')

options=('!strip')

source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[0]}.tar.gz")
source_aarch64=("${_pkgname}-${arch[1]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[1]}.tar.gz")
source_armv7h=("${_pkgname}-${arch[2]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_barch[2]}.tar.gz")
sha256sums_x86_64=('87db4fed5f871dec089f75d0d1b9164e015357b7b56a68ec0b378947729c923b')
sha256sums_aarch64=('a9113d4a4eb3e9e9ef9ac668606710f1dd337da601552d450f18cf76de332b90')
sha256sums_armv7h=('1d383ea1935ab04523609f48da167838bb87f6f06a6cb8e1eaa4766e76467580')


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
