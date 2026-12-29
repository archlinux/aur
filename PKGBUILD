# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Radiolin <anton.osi2011@gmail.com>
pkgname=mangojuice
pkgver=1.0.1
pkgrel=1
pkgdesc="A convenient alternative to GOverlay for configuring MangoHud"
arch=(x86_64)
url="https://github.com/radiolamp/${pkgname}"
license=(GPL-3.0-or-later)
depends=(
  glib2
  glibc
  graphene
  gtk4
  hicolor-icon-theme
  libadwaita
  libarchive
  libgee
  libsoup3
  pango
  mangohud
)
makedepends=(
  git
  meson
  vala
)

optdepends=(
  vulkan-tools
  mesa-utils
  vkbasalt
)

options=(!debug)
source=(${pkgname}-${pkgver}.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz)
b2sums=('57072f30b08b4fb59ccde34bc977cd6fad385cdbfad20898a8e733c164106116ede0a72db9c1fb93b040d72c64333564e22ab5ed920db73e47a3f29e178b58e9')

build() {
  arch-meson ${pkgname}-$pkgver build
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
