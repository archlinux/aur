# Maintainer: Martin Rys <https://rys.rs/contact>
# Contributor: zocker_160 <zocker1600 at posteo dot net>

pkgname=rehex-git
_gitname=rehex
pkgver=0.65.0.r3.gf3fc4d9
pkgrel=1
pkgdesc="A cross-platform (Windows, Linux, macOS) hex editor for reverse engineering, and everything else (git version)"
arch=('x86_64')
url="https://github.com/solemnwarning/rehex"
license=('GPL-2.0-only')
depends=(
	'botan'
	'capstone'
	'jansson'
	'lua>=5.3'
	'wxwidgets-gtk3'
)
makedepends=(
	'busted'
	'git'
	'perl-template-toolkit'
	'zip'
)
conflicts=('rehex')
source=("git+https://github.com/solemnwarning/rehex.git")
sha256sums=('SKIP')

# Rehex makes tags against a non-existent branch https://github.com/solemnwarning/rehex/issues/294
pkgver() {
	cd "${srcdir}/${_gitname}"
	tag=$(git tag --sort=-version:refname | head -1)
	printf '%s.r%s.g%s' "${tag}" "$(git rev-list --count "${tag}^..HEAD")" "$(git rev-parse --short HEAD)"
}

build() {
	cd "${srcdir}/${_gitname}"
	make prefix="/usr"
}

package() {
	cd "${srcdir}/${_gitname}"
	make DESTDIR="${pkgdir}" prefix="/usr" install
}
