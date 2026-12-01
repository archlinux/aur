pkgname=mako-boi-git
pkgver=r665.92f94e7
pkgrel=1
pkgdesc='A lightweight notification daemon for Wayland, mako-boi fork with control center, action buttons & dnd'
arch=('x86_64' 'aarch64')
url='https://github.com/SsubezZ/mako-boi'
license=('MIT')
depends=(
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'pango'
  'systemd-libs'
  'wayland'
)
makedepends=(
  'git'
  'meson'
  'scdoc'
  'wayland-protocols'
)
provides=('mako' 'notification-daemon')
conflicts=('mako')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd mako-boi
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd mako-boi
  arch-meson build -Dsd-bus-provider=libsystemd
  meson compile -C build
}

package() {
  cd mako-boi
  meson install -C build --destdir "$pkgdir"
}
