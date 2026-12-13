# Maintainer: Allan Chain <allan-chainatoutlookdotcom>
pkgname=sane-break
pkgver=0.10.8
pkgrel=1
pkgdesc="A gentle break reminder that helps you avoid mindlessly skipping breaks."
arch=('x86_64')
url="https://github.com/AllanChain/sane-break"
license=('GPL-3.0-or-later')
depends=(
  "qt6-base"
  "qt6-multimedia"
  "hicolor-icon-theme" # needed for hicolor theme hierarchy
  "libx11"
  "libxss"
  "wayland"
  "layer-shell-qt"
  "cli11"
)
makedepends=(
  "cmake"
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bc9b842b55bfcb56f103ee8556ad0132b5e9e775ba6d90bd2341d524089207f6')

build() {
  cd "$pkgname-$pkgver"

  # Upstream uses NDEBUG to select release paths (db/socket/lock filenames),
  # not just assert(). Build type None keeps makepkg's -O2, so define it here.
  export CXXFLAGS+=" -DNDEBUG"
  cmake -DCMAKE_BUILD_TYPE=None .
  cmake --build . --parallel
}

package() {
  cd "$pkgname-$pkgver"

  cmake --install . --prefix "$pkgdir/usr"
}
