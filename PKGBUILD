# Maintainer: Piyush <piyushxcoder at gmail dot com>
pkgname=duxpad-git
pkgver=0.1.0.r5.g933c695
pkgrel=1
pkgdesc="Rich text notes in a slide panel for Dux Modular Shell, saved as Markdown"
arch=('x86_64')
url="https://github.com/PiyushXCoder/duxpad"
license=('MIT')
depends=('dux-shell>=2.2' 'qt6-base' 'qt6-declarative' 'md4c' 'glibc' 'libgcc' 'libstdc++')
makedepends=('git' 'cmake' 'ninja')
provides=("duxpad=${pkgver%%.r*}")
conflicts=('duxpad')
install=duxpad.install
source=("duxpad::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd duxpad
  local v
  v=$(sed -n 's/.*"version": *"\([^"]*\)".*/\1/p' plugin.json)
  printf '%s.r%s.g%s' "$v" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cmake -S duxpad -B build -G Ninja -DCMAKE_BUILD_TYPE=None -Wno-dev
  cmake --build build
}

check() {
  # The editor tests compare drawn text, so they depend on the fonts installed; these don't.
  FUZZ_SECONDS=2 ctest --test-dir build --output-on-failure -R 'markdown|store'
}

package() {
  local dest="$pkgdir/etc/xdg/quickshell/dms-plugins/duxpad"
  cd duxpad
  install -Dm644 -t "$dest" plugin.json ./*.qml
  install -Dm644 -t "$dest/core" core/*.qml
  install -Dm644 -t "$dest/ui" ui/*.qml
  install -Dm644 -t "$dest/native" native/qmldir
  install -Dm755 -t "$dest/native" ../build/stage/native/libduxpadnative.so
  install -Dm644 -t "$pkgdir/usr/share/doc/duxpad" README.md
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
