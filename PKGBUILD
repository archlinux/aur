# Maintainer: Alexander R. <srwork@gmail.com>

pkgname=notepad-plus-plus-qt
pkgver=8.9.9.1
pkgrel=1
pkgdesc="Notepad and source code editor (Qt port of Notepad++)"
license=('GPL-3.0-or-later')
url="https://github.com/Alexander-r/notepad-plus-plus.git"
arch=('x86_64')
depends=('qt6-base' 'qt6-5compat' 'hunspell' 'hicolor-icon-theme' 'qtermwidget')
makedepends=('cmake')
source=("notepad-plus-plus-$pkgver.tar.gz::https://codeload.github.com/Alexander-r/notepad-plus-plus/tar.gz/refs/tags/v${pkgver}")
sha256sums=('8311e54566d21e29da73fa70246e6061c1315ccab9a62cfe7248c19007865f22')

build() {
  cd "$srcdir/notepad-plus-plus-$pkgver"
  cmake -B build \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_BUILD_TYPE=None \
    -DNPP_BUILD_TESTS=OFF
  cmake --build build
}

package() {
  cd "$srcdir/notepad-plus-plus-$pkgver"
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/notepad-plus-plus/"
}
