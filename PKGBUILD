# Maintainer: Erwin Iosef <erwiniosef@gmail.com>
# Contributor: Philip Goto <philip.goto@gmail.com>

pkgname=crosswords-puzzle-sets-gnome
pkgver=0.4.6
pkgrel=1
pkgdesc='Additional official English puzzles for the app Crosswords'
arch=(any)
url='https://gitlab.gnome.org/jrb/puzzle-sets-gnome'
license=('GPL-3.0-or-later')
depends=('crosswords')
makedepends=('meson')
_srcdir="puzzle-sets-gnome-${pkgver}"
source=("${url}/-/archive/${pkgver}/${_srcdir}.tar.gz")
b2sums=('2116606248c46c8f60233016da8f53047ee76ac459af463066c17dff6e6ab5aa319dc055444ea4187626bd9561070e623513423caa2a0013687e9d255a1e2d2f')

build() {
	arch-meson "${_srcdir}" build
	meson compile -C build
}

check() {
	meson test -C build --print-errorlogs
}

package() {
	meson install -C build --destdir "${pkgdir}"
}
