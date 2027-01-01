# Maintainer: Landon Porter <dev@mazylol.com>

_pkgname=bling
pkgname="${_pkgname}-git"
pkgver=r40.ce41910
pkgrel=1
pkgdesc="Minimal system info fetcher made in C"
url="https://codeberg.org/mazylol/bling"
arch=('x86_64')
license=('GPL-3.0-only')
makedepends=('git' 'meson')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source=("${_pkgname}::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/${_pkgname}"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    arch-meson "${_pkgname}" build -Dwerror=false
    meson compile -C build
}

package() {
    meson install -C build --destdir "$pkgdir"
}
