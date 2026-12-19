# Maintainer: Martin Rys <https://rys.rs/contact>
# Contributor: zocker_160 <zocker1600 at posteo dot net>
# Contributor: Joel Snape <aur@sna.pe>

pkgname=rehex
# TODO(Martin): Drop the wxwidgets patch on next update
pkgver=0.65.0
pkgrel=1
pkgdesc="A cross-platform (Windows, Linux, macOS) hex editor for reverse engineering, and everything else"
arch=('x86_64')
url="https://github.com/solemnwarning/rehex"
license=('GPL-2.0-only')
depends=('jansson' 'capstone' 'wxwidgets-gtk3' 'lua>=5.5' 'botan')
makedepends=('zip' 'perl-template-toolkit' 'busted' 'git')
source=("${pkgname}-${pkgver}::git+https://github.com/solemnwarning/rehex.git#tag=${pkgver}"
        'rehex-wxwidgets.patch')
sha256sums=('985fcb42e78ac8e08c9058754bf65aba879b301a5c962236918c6155cbdd687e'
            'c5a53aa28105ceb1561596185a0011274ff618b8f7966e641d32b78e09af6699')

prepare() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	patch -Np1 -i "${srcdir}/rehex-wxwidgets.patch"
}

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	make prefix="/usr"
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"
	make DESTDIR="${pkgdir}/" prefix="/usr" install
}
