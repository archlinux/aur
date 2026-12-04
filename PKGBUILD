# Maintainer: Aleksey Smirnov <debugger94 at gmail dot com>

pkgname=gnome-boxes-fb
pkgver=51beta.r530.g43a614c
pkgrel=1
pkgdesc='Simple GNOME application to access virtual systems (Felipe Borges fork)'
arch=(x86_64)
url='https://gitlab.gnome.org/felipeborges/boxes'
license=(GPL-3.0-or-later)
depends=(
  dconf
  glib2
  glibc
  gtk4
  gtksourceview5
  hicolor-icon-theme
  libadwaita
  libdex
  libmks
  libosinfo
  libvirt-glib-fb
  passt
  qemu-desktop
  spice-gtk
  vte4
)
makedepends=(
  blueprint-compiler
  desktop-file-utils
  git
  glib2-devel
  meson
  vala
)
checkdepends=(appstream)
optdepends=(
  'swtpm: TPM 2.0 emulation (required for Windows 11)'
  'pipewire-pulse: guest audio via the PulseAudio backend'
  'qemu-full: full set of QEMU emulators and drivers'
)
provides=(gnome-boxes)
conflicts=(gnome-boxes)
source=("git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd boxes
  local ver
  ver=$(grep -oP "(?<!_)version:\s*'\K[^']+" meson.build | head -n1 | sed 's/\.\([a-zA-Z]\)/\1/')
  printf '%s.r%s.g%s' "$ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  arch-meson boxes build \
    -D profile=default \
    -D docs=disabled
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
