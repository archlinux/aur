# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=minfrin
_gitname=tarmux
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="A tool to multiplex and demultiplex streams from pipes to tar and back again."

pkgver=1.0.4
pkgrel=1
_gitversion=tarmux-${pkgver}

arch=('x86_64' 'aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=("Apache-2.0")

provides=("${_appname}" "${_appname%mux}demux")

depends=('glibc' 'libarchive')

options=('!debug' '!strip')

source=("${pkgname}-${pkgver}.tgz::${_ghurl}/archive/${_gitversion}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('08a1b1eaed313de9b79401b9490f65bf61638bdb1e1811434f9f82e80628ed12')


prepare() {
	cd "${srcdir}/${_appname}-${pkgname}-${pkgver}" || exit

	autoreconf -fi
	./configure --prefix="/usr"
}

build() {
	cd "${srcdir}/${_appname}-${pkgname}-${pkgver}" || exit

	make
}

check() {
	cd "${srcdir}/${_appname}-${pkgname}-${pkgver}" || exit

	./${_appname} --version
}

package() {
	cd "${srcdir}/${_appname}-${pkgname}-${pkgver}" || exit

	make DESTDIR="${pkgdir}" install
}
