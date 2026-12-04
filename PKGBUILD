# Maintainer: Aleksey Smirnov <debugger94 at gmail dot com>

pkgname=libvirt-glib-fb
pkgver=6.0.0.r1021.g5ced8ab
pkgrel=1
pkgdesc='GLib bindings for libvirt (Felipe Borges fork for GNOME Boxes)'
arch=(x86_64)
url='https://gitlab.gnome.org/felipeborges/libvirt-glib'
license=(LGPL-2.1-or-later)
depends=(glib2 glibc libvirt libxml2)
makedepends=(git glib2-devel gobject-introspection meson vala)
provides=(libvirt-glib libvirt-glib-1.0.so=0-64 libvirt-gconfig-1.0.so=0-64 libvirt-gobject-1.0.so=0-64)
conflicts=(libvirt-glib)
source=("git+$url.git#branch=boxes")
sha256sums=('SKIP')

pkgver() {
  cd libvirt-glib
  local ver
  ver=$(grep -oP "(?<!_)version:\s*'\K[^']+" meson.build | head -n1)
  printf '%s.r%s.g%s' "$ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  arch-meson libvirt-glib build \
    -D docs=disabled \
    -D tests=disabled \
    -D introspection=enabled \
    -D vapi=enabled \
    -D rpath=disabled \
    -D git_werror=disabled
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
