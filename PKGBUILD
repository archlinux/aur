# Maintainer: Landon Porter <dev@mazylol.com>

_pkgname=crain
pkgname="${_pkgname}-git"
pkgver=r40.f66217c
pkgrel=1
pkgdesc="the worst storm this side of the silicon (terminal-based rain)"
url="https://codeberg.org/mazylol/crain"
arch=('x86_64')
license=('GPL-3.0-only')
depends=('ncurses')
makedepends=('git' 'clang' 'meson' 'ninja' 'pkgconf')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')
options=('!strip')

pkgver() {
    cd "$srcdir/${_pkgname}"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    cd "$srcdir/${_pkgname}"
    CC=clang meson setup build --prefix=/usr --buildtype=release
    meson compile -C build
}

package() {
    cd "$srcdir/${_pkgname}"
    meson install -C build --destdir "$pkgdir"
}
