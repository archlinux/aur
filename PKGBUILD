# Maintainer: Balázs Batári <bayi@bayi.hu>
pkgname=qdmenu
pkgver=v2.0
pkgrel=1
pkgdesc="A QML launcher similar to dmenu"
arch=('x86_64')
url=https://github.com/bayi/qdmenu
license=('MIT')
depends=('qt6-base' 'qt6-declarative' 'qt6-svg')
makedepends=('git' 'cmake')
source=("$pkgname::git+https://github.com/bayi/qdmenu.git")
md5sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  git describe --tags | sed 's|-|.|g'
}

build() {
  cmake -B build -S "$pkgname" -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
