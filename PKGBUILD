# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>

_pkgname="amber-mpris-qt5"
pkgname="${_pkgname}-git"
pkgver=r117.0dc2c15
pkgrel=1
pkgdesc="Qt and QML MPRIS interface and adaptor"
arch=("x86_64")
url="https://github.com/sailfishos/amber-mpris"
license=("LGPL-2.1-or-later")
provides=("${_pkgname}")
conflicts=("${_pkgname}" "amber-mpris")
depends=("qt5-base" "qt5-declarative")
makedepends=("git")
sha512sums=('SKIP')
source=("${pkgname}::git+${url}.git")

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "${srcdir}/${pkgname}"
  qmake PREFIX=/usr && make
}

package() {
  cd "${srcdir}/${pkgname}"
  INSTALL_ROOT="$pkgdir" make install
}
