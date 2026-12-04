# Maintainer: Aleksey Smirnov <debugger94 at gmail dot com>

pkgname=libmks
pkgver=1.0alpha.r285.g103803f
pkgrel=1
pkgdesc='Mouse, Keyboard and Screen widget library for the QEMU DBus display'
arch=(x86_64)
url='https://gitlab.gnome.org/GNOME/libmks'
license=(LGPL-2.1-or-later)
depends=(
  cairo
  glib2
  glibc
  gst-plugins-base-libs
  gstreamer
  gtk4
  libdex
  libgcc
  vte4
)
makedepends=(git glib2-devel gobject-introspection meson vala)
source=("git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd libmks
  local ver
  ver=$(grep -oP "(?<!_)version:\s*'\K[^']+" meson.build | head -n1 | sed 's/\.\([a-zA-Z]\)/\1/')
  printf '%s.r%s.g%s' "$ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  arch-meson libmks build \
    -D introspection=enabled \
    -D vapi=true \
    -D tests=false \
    -D sysprof=disabled \
    -D docs=false \
    -D install-tools=false
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
