# Maintainer: Robert Holak <rholak@users.noreply.github.com>
# Contributor: Tobi Lütke <tobi@lutke.com>
# Adapted from https://github.com/omacom/omarchy-pkgs (MIT).

pkgname=omasnap
pkgver=1.27.0
pkgrel=1
pkgdesc='Native Wayland screenshot and annotation overlay for Hyprland'
arch=('x86_64' 'aarch64')
url='https://github.com/omacom/omasnap'
license=('MIT' 'OFL-1.1' 'ISC') # OFL: bundled fonts; ISC: Lucide icons
depends=(
  'glibc'
  'hicolor-icon-theme'
  'hyprland'
  'layer-shell-qt'
  'libdeflate'
  'libgcc'
  'libstdc++'
  'qt6-base'
  'tesseract'
  'tesseract-data-eng'
  'wayland'
  'wl-clipboard'
  'xdg-utils'
)
makedepends=('cmake' 'ninja' 'wayland-protocols')
options=('!debug')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9e5000be952a8204328c470f20c1309d501eb995ea04c9d1f9508ee978d58540')

build() {
  cmake -S "$pkgname-$pkgver" -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

check() {
  # Upstream's lint test is left out: it checks style, not the build.
  local runtime
  runtime=$(mktemp -d)
  XDG_RUNTIME_DIR="$runtime" QT_FORCE_STDERR_LOGGING=1 \
    ctest --test-dir build -R '^omasnap_tests$' --output-on-failure --no-tests=error
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  install -Dm644 "$pkgname-$pkgver/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname/"
}
