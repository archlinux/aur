# Maintainer: willow <willow@purring.fyi>

pkgname=hare-toml
pkgver=0.2.1
pkgrel=2
pkgdesc='TOML implementation for Hare'
arch=('any')
url="https://codeberg.org/lunacb/${pkgname}"
license=('MIT')
depends=('hare')
checkdepends=('hare-json')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
b2sums=('4ea1b204607469aee353dc2f8e9aa980a6d415874f394cb44326353baf1115a085d0eb2168f1a344fed020eacdec8efe5b7c031d3f223a0d4cc116a5a63715d2')

check() {
  cd $pkgname

  make check
}

package() {
  cd $pkgname

  make DESTDIR="${pkgdir}" PREFIX=/usr install
}
