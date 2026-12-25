pkgname=bobby
pkgver=51.0.2
pkgrel=2
pkgdesc="View SQLite databases"
arch=('x86_64')
url="https://github.com/hbons/Bobby"
license=('GPL-3.0-or-later')
depends=('glibc' 'gtk4' 'libadwaita' 'libgcc' 'sqlite')
makedepends=('cargo' 'meson' 'ninja')
conflicts=('bobby-git' 'bobby-bin')
source=("https://github.com/hbons/Bobby/releases/download/v${pkgver}/Bobby-${pkgver}.tar.xz")
sha256sums=('e7247813c6179104466d3be1bc667211ef7a6017b4ca1e65b428f9c673425a5a')

prepare() {
  cd "Bobby-${pkgver}"
  sed -i 's/rusqlite = { version = "0.37.0", features = \["bundled"\] }/rusqlite = "0.37.0"/' Cargo.toml
  sed -i 's/^strip = true$/strip = false/' Cargo.toml
}

build() {
  arch-meson "Bobby-${pkgver}" build
  ninja -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  DESTDIR="${pkgdir}" ninja -C build install
}
