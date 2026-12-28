# Maintainer: willow <willow@purring.fyi>

_pkgname=hare-toml
pkgname=hare-toml-git
pkgver=0.2.1.r0.g9d093e8
pkgrel=1
pkgdesc='TOML implementation for Hare'
arch=('any')
url="https://codeberg.org/lunacb/${_pkgname}"
license=('MIT')
depends=('hare')
makedepends=('git')
checkdepends=('hare-json')
provides=("hare-toml=${pkgver}")
conflicts=('hare-toml')
source=("git+${url}")
md5sums=('SKIP')

pkgver() {
  cd $_pkgname

  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

check() {
  cd $_pkgname

  make check
}

package() {
  cd $_pkgname

  make DESTDIR="${pkgdir}" PREFIX=/usr install
}
