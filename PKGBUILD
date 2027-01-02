# Maintainer: TheElevatedOne <adam.mlady@elevated.red>

pkgname=better-selector-git
_pkgname=better-selector
pkgver=0.1.0_r3_g5042242
pkgrel=2
pkgdesc='Screen-share picker for xdg-desktop-portal-hyprland that remembers what each app shares (git version)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/better-selector'
license=('GPL-3.0-or-later')
depends=(
  'cairo'
  'glib2'
  'glibc'
  'gtk3'
  'libgcc'
  'libstdc++'
  'wayland'
)
makedepends=('cmake' 'git' 'ninja' 'nlohmann-json' 'pkgconf')
checkdepends=('dbus' 'python-gobject')
optdepends=(
  'slurp: share a region of a screen'
  'xdg-desktop-portal-hyprland: the portal of Hyprland, which starts the picker'
  'xdg-desktop-portal-wlr: the portal of wlroots compositors, which starts the picker with --wlr'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  (
    set -o pipefail
    git describe --long --tags --abbrev=7 2>/dev/null | sed 's/\([^-]*-g\)/r\1/;s/-/_/g' ||
      printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

build() {
  cmake -B build -S "$_pkgname" -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -Wno-dev
  cmake --build build
}

check() {
  ctest --test-dir build --output-on-failure
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  cd "$_pkgname"
  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$_pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
