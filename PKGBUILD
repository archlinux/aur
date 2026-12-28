# Maintainer: eslachance <eslachance@users.noreply.github.com>
pkgname=winmiddle-git
pkgver=0.3.0.r0.g2035654
pkgrel=1
pkgdesc="Windows-faithful middle-click autoscroll for Linux (Plasma/Wayland) — git"
arch=('x86_64')
url="https://github.com/eslachance/winmiddle"
license=('MIT')
depends=(
  'python'
  'python-evdev'
  'python-pyqt6'
  'layer-shell-qt'
)
makedepends=(
  'git'
  'python-build'
  'python-installer'
  'python-wheel'
  'python-hatchling'
  'cmake'
  'kwin'
)
optdepends=(
  'kwin: focus/cursor helper script + cursor-hiding effect (recommended on Plasma)'
  'python-gobject: AT-SPI scrollable-under-cursor probing'
  'at-spi2-core: accessibility bus for scroll probing'
)
provides=('winmiddle')
conflicts=('winmiddle')
install=winmiddle.install
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/winmiddle"
  git describe --long --tags --abbrev=7 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' \
    || printf "0.3.0.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd "$srcdir/winmiddle"
  python -m build --wheel --no-isolation
  # KWin effect: hides the real pointer while autoscroll pins it. Tied to the
  # exact KWin version (KWin skips it after an upgrade) — rebuild this package then.
  cmake -S kwin-effect -B build-effect -DCMAKE_BUILD_TYPE=Release -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build-effect
}

package() {
  cd "$srcdir/winmiddle"
  python -m installer --destdir="$pkgdir" --prefix=/usr dist/*.whl
  bash packaging/install-data.sh "$pkgdir"
  DESTDIR="$pkgdir" cmake --install build-effect
}
