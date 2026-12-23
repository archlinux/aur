pkgname=bobby-git
pkgver=51.0.2.r15.gdc95f81
pkgrel=1
pkgdesc="View SQLite databases (git version)"
arch=('x86_64')
url="https://github.com/hbons/Bobby"
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'gtk4' 'libadwaita' 'sqlite')
makedepends=('git' 'cargo' 'meson' 'ninja')
provides=("bobby=${pkgver}")
conflicts=('bobby' 'bobby-bin')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd Bobby
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd Bobby
  sed -i 's/rusqlite = { version = "0.37.0", features = \["bundled"\] }/rusqlite = "0.37.0"/' Cargo.toml
  sed -i 's/^strip = true$/strip = false/' Cargo.toml
}

build() {
  arch-meson Bobby build
  ninja -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  DESTDIR="${pkgdir}" ninja -C build install
}
