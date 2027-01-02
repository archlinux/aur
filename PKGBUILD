# Maintainer: twa022 <twa022 at gmail dot com>

pkgname=thunar-disk-usage-plugin
pkgver=0.1.0
pkgrel=1
pkgdesc="Show what takes up the space in a folder as a ring chart in Thunar"
arch=('x86_64')
license=('GPL-2.0-or-later')
url="https://docs.xfce.org/xfce/thunar/thunar-disk-usage-plugin"
groups=('xfce4-goodies')
depends=('thunar')
makedepends=('meson')
source=("https://archive.xfce.org/src/thunar-plugins/${pkgname}/${pkgver%.*}/${pkgname}-${pkgver}.tar.xz")
sha256sums=('757d8b500f46cf8fcf5ea7031119838d28942e1d14dff569b09064eebd58296c')

build() {
  arch-meson ${pkgname}-${pkgver} build \
    --localstatedir=/var
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
