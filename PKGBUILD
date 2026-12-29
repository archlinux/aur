# Maintainer: Nakanomk <56832666+Nakanomk@users.noreply.github.com>

pkgname=seekey-git
pkgver=0.3.4.r56.gdc69bc1
pkgrel=1
pkgdesc='Wayland keyboard visualizer with floating key bubbles (git version)'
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
  'git'
  'pkgconf'
)
checkdepends=('dbus' 'util-linux' 'xorg-server-xvfb' 'xorg-xauth')
optdepends=(
  'fuzzel>=1.11: native settings menu for --config-gui (otherwise built-in GTK)'
)
provides=("seekey=$pkgver")
conflicts=('seekey')
install=seekey.install
source=("seekey::git+$url.git#branch=main")
# VCS sources are intentionally checksummed as SKIP: their contents are
# selected by Git and pkgver(), not by a fixed archive hash.
sha256sums=('SKIP')

pkgver() {
  cd seekey

  local version
  version=$(awk -F '"' '/^#define SEEKEY_VERSION / { print $2; exit }' \
    src/seekey.h)
  printf '%s.r%s.g%s' \
    "$version" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

build() {
  make -C seekey PREFIX=/usr
}

check() {
  make -C seekey PREFIX=/usr check
}

package() {
  make -C seekey DESTDIR="$pkgdir" PREFIX=/usr install

  mv "$pkgdir/usr/share/licenses/seekey" "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 seekey/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
