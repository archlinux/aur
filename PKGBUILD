# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=BlackKostia
_gitname=duop
_appname=${_gitname}
pkgname=${_appname}
pkgdesc="Dual-pane terminal file manager for Linux"

pkgver=3.10.5
pkgrel=1
_gitversion=v${pkgver}

arch=('x86_64' 'aarch64')

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('MIT')

provides=("${_appname}")

makedepends=('binutils' 'make' 'python' 'gcc' 'clang')

options=('!buildflags' '!lto' '!debug')

source=("${pkgname}-${pkgver}.tgz::${url}/archive/${_gitversion}.tar.gz")
sha256sums=('b1a9f18c1a1bfbb9d70cb306a65bb72b5ae5d5064bab77ac5d468f63f01a854e')


build() {
	cd "${srcdir}/${_appname}-${pkgver}/" || exit

	if [[ ${CARCH} == ${arch[1]} ]]; then
		make release ARCH=${arch[1]} AS=as LD=ld WERROR=
	else
		make release ARCH=${arch[0]} WERROR=
	fi
}

# check() {
# 	cd "${srcdir}/${_appname}-${pkgver}/" || exit
#
# 	make test
# 	make test-smart
# }

package() {
	cd "${srcdir}/${_appname}-${pkgver}/" || exit

	install -Dm755 ${_appname} -t "${pkgdir}/usr/bin/"

	install -Dm755 scripts/${_appname}-cd.sh -t "${pkgdir}/usr/share/${_appname}/"

	install -Dm755 lang/*.lang -t "${pkgdir}/usr/share/${_appname}/lang/"
	install -Dm755 layouts/*.layout -t "${pkgdir}/usr/share/${_appname}/layouts/"

	install -Dm644 README.md docs/USER_GUIDE.md docs/HOTKEYS.md -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
