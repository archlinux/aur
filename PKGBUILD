# Maintainer: aur.chaotic.cx
# Contributor: BrainDamage <braindamage springlobby.info>

_pkgname="eqonomize"
pkgname="$_pkgname"
pkgver=1.5.14
pkgrel=1
pkgdesc="Efficient and easy accounting for the small household economy"
url="https://github.com/Eqonomize/Eqonomize"
license=('GPL-3.0-or-later')
arch=('x86_64')

depends=(
  'qt6-charts'
  'qt6-base'
  'hicolor-icon-theme'
)

_pkgsrc="$pkgname-$pkgver"
_pkgext="tar.gz"
source=("$_pkgsrc.$_pkgext"::"$url/releases/download/v$pkgver/$_pkgsrc.$_pkgext")
sha256sums=('3472ae366828481397ba09d3ee6294742c34196f91514b61b6ebd7bba3ac7139')

build() {
  cd "$_pkgsrc"
  qmake6 PREFIX=/usr \
    QMAKE_CFLAGS="${CFLAGS}" \
    QMAKE_CXXFLAGS="${CXXFLAGS}" \
    QMAKE_LFLAGS="${LDFLAGS}"
  make
}

package() {
  cd "$_pkgsrc"
  make INSTALL_ROOT="$pkgdir" DESTDIR="$pkgdir" install
}
