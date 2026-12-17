pkgname=vlmx-git
pkgver=r31.a89289b
pkgrel=1
pkgdesc='A Wayland volume mixer layer shell'
arch=('x86_64' 'aarch64')
url='https://github.com/SsubezZ/vlmx'
license=('MIT')
depends=(
  'cairo'
  'glib2'
  'libpulse'
  'pango'
  'playerctl'
  'wayland'
)
makedepends=(
  'git'
  'meson'
  'scdoc'
  'wayland-protocols'
)
provides=('vlmx')
conflicts=('vlmx')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd vlmx
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd vlmx
  arch-meson build
  meson compile -C build
}

package() {
  cd vlmx
  meson install -C build --destdir "$pkgdir"
}
