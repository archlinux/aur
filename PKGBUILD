# Maintainer: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Radiolin <anton.osi2011@gmail.com>
pkgname=mangojuice
pkgver=1.0.0
pkgrel=1
pkgdesc="A convenient alternative to GOverlay for configuring MangoHud"
arch=(x86_64)
url="https://github.com/radiolamp/${pkgname}"
license=(GPL-3.0-or-later)
depends=(
  glib2
  glibc
  gtk4
  hicolor-icon-theme
  libadwaita
  libgee
  pango
  mangohud
  fontconfig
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
b2sums=('ee5f5d18cf8ddb8bbbdeadbeae664d10ec1e5d205a14bf84c669b6a7673d1c7ae84357b23999e0ce1d390cc383c10bc716b73907717eba19725968f8801e03af')

build() {
  arch-meson ${pkgname}-$pkgver build
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
