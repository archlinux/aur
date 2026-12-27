# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=schachmat
_gitname=wego
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Weather app for the terminal"

pkgver=3.1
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
sha256sums_x86_64=('d17c900b57161951e4c76d3bf2fdc5958b88e85ceb17c489006ebfe11eed6af3')
sha256sums_aarch64=('2b86f08330f950737f458276ad5e0e752566df1e82a1ec4bd7fd9886af641073')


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
