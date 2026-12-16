# Maintainer: twa022 <twa022 at gmail dot com>

pkgname=polo-tweaks
pkgver=1.1.0
pkgrel=1
pkgdesc="Settings program for Polo wayland compositor"
arch=('x86_64')
url="https://github.com/mate-desktop/polo-tweaks"
license=('GPL-3.0-or-later')
depends=('polo' 'mate-desktop>=1.29.3')
makedepends=('vala' 'meson')
source=("${pkgname}-${pkgver}.tar.xz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.xz")
sha256sums=('6e0815e4c639bfec569f4ea0954f2c57b69cae60e3784f1c69b9aa2ef5e97d07')

build() {
  local meson_options=(
  )
  arch-meson "${pkgname}-${pkgver}" build "${meson_options[@]}"
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
