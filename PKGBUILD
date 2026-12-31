# Maintainer: Hao Long <aur@esd.cc>

pkgname=byte
pkgver=1.0.1
pkgrel=1
pkgdesc="A small and fast Apple Music player for the Linux desktop"
arch=("x86_64")
url="https://github.com/alainm23/byte"
license=("GPL-3.0-or-later")
depends=("dconf"
         "gdk-pixbuf2"
         "glib2"
         "glibc"
         "gtk4"
         "hicolor-icon-theme"
         "json-glib"
         "libadwaita"
         "libsoup3"
         "sqlite")
makedepends=("meson"
             "vala")
optdepends=("google-chrome: Widevine DRM backend for Apple Music playback")
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('7e118f9b6a8196da2ab9580ecd9774f95ae4ea462c30550d2897fac7441ccb5e')

build() {
  arch-meson "${pkgname}-${pkgver}" build
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
}
