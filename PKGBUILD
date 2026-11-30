# Maintainer : MorsMortium <mors.mortium.8@protonmail.com>

_pkgname="amber-mpris"
pkgname="${_pkgname}-git"
pkgver=r117.0dc2c15
pkgrel=1
pkgdesc="Qt and QML MPRIS interface and adaptor"
arch=("x86_64")
url="https://github.com/sailfishos/${_pkgname}"
license=("LGPL-2.1-or-later")
provides=("${_pkgname}")
conflicts=("${_pkgname}" "amber-mpris-qt5")
depends=("qt6-base" "qt6-declarative")
makedepends=("git")
sha512sums=('SKIP')
source=("${pkgname}::git+${url}.git")

pkgver() {
  cd "${srcdir}/${pkgname}"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "${srcdir}/${pkgname}"
  qmake6 PREFIX=/usr && make
}

package() {
  cd "${srcdir}/${pkgname}"
  INSTALL_ROOT="$pkgdir" make install
}
