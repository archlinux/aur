# Maintainer: aur.chaotic.cx

_pkgname="pebbles"
pkgname="$_pkgname"
pkgver=3.1.1
pkgrel=1
pkgdesc="An easy to use yet powerful calculator app"
url="https://github.com/SubhadeepJasu/pebbles"
license=('GPL-3.0-or-later')
arch=('x86_64')

depends=(
  'granite7'
  'gtk4'
  'libadwaita'
  'python'
  'python-dateutil'
  'python-gobject'
  'python-matplotlib'
  'python-numpy'
)
makedepends=(
  'blueprint-compiler'
  'gobject-introspection'
  'meson'
  'sassc'
  'vala'
)

provides=("$_pkgname")
conflicts=("$_pkgname")

_pkgsrc="$_pkgname-$pkgver"
_pkgext="tar.gz"
source=("$_pkgsrc.$_pkgext"::"$url/archive/refs/tags/v$pkgver.$_pkgext")
sha256sums=('24223a7ee26b9a899d29cb423c71adcfce2ff2210563a4944792a3488bd5ef73')

build() {
  arch-meson build "$_pkgsrc"
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
