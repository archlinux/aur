# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=schachmat
_gitname=wego
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Weather app for the terminal"

pkgver=3.1.1
pkgrel=1
_gitversion=${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux_amd64' 'linux_arm64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('ISC')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

source_x86_64=("${_appname}-${arch[0]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}_${_gitversion}_${_barch[0]}.tar.gz")
source_aarch64=("${_appname}-${arch[1]}-${pkgver}.tgz::${_ghurl}/releases/download/${_gitversion}/${_gitname}_${_gitversion}_${_barch[1]}.tar.gz")
sha256sums_x86_64=('a518e4fd6df717dfd38d2441cf29e535f0b1e94d3a068d09508ba326dc51f2ae')
sha256sums_aarch64=('38808ea71f8a8ae0ce069127acdf2914a011e233d1a2ee28bc9c013fe4cd7a8a')


build() {
	cd "${srcdir}/" || exit

	./${_appname} --man > ${_appname}.1
}

package() {
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" -t "${pkgdir}/usr/bin/"

	install -Dm644 "${_appname}.1" -t "${pkgdir}/usr/share/man/man1/"

	install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
