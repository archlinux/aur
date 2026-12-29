# Maintainer: Nakanomk <56832666+Nakanomk@users.noreply.github.com>

pkgname=seekey
pkgver=0.3.4
pkgrel=1
pkgdesc='Wayland keyboard visualizer with floating key bubbles'
arch=('x86_64')
url='https://github.com/Nakanomk/Seekey'
license=('MIT')
depends=(
  'cairo'
  'glib2'
  'glibc'
  'gtk4'
  'gtk4-layer-shell'
  'json-glib'
  'libevdev'
  'libgcc'
  'libinput>=1.19'
  'ncurses'
  'pango'
  'systemd-libs'
  'wayland'
)
makedepends=(
  'gettext'
  'pkgconf'
)
checkdepends=('dbus' 'util-linux' 'xorg-server-xvfb' 'xorg-xauth')
optdepends=(
  'fuzzel>=1.11: native settings menu for --config-gui (otherwise built-in GTK)'
)
install=seekey.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('191dd44c1f51c2a081bce7730b0e4bf2270abf7afb8b516de1717a19f8ab492a')

build() {
  make -C "Seekey-$pkgver" PREFIX=/usr
}

check() {
  make -C "Seekey-$pkgver" PREFIX=/usr check
}

package() {
  make -C "Seekey-$pkgver" DESTDIR="$pkgdir" PREFIX=/usr install

  install -Dm644 "Seekey-$pkgver/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
