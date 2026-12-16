# Maintainer: ohli <olifriedrich at gmail dot com>
# Previous maintainer: MiguVT <contacto@miguvt.com>
# Previous maintainer: Dråfølin <derg@drafolin.ch>

pkgname=high-tide
pkgver=1.17.1
pkgrel=1
pkgdesc="Linux client for TIDAL streaming service"
url="https://github.com/Nokse22/high-tide"
arch=(any)
license=(GPL-3.0-or-later)
depends=(
  dconf
  glib2
  gst-plugins-base
  gst-plugins-good
  gst-plugin-gtk4
  gstreamer
  gtk4
  hicolor-icon-theme
  libadwaita
  libportal
  libsecret
  org.freedesktop.secrets
  python
  python-gobject
  'python-pypresence>=4.6.2'
  python-requests
  'python-tidalapi>=0.8.11'
  python-urllib3
  xdg-desktop-portal
)
optdepends=(
  'alsa-utils: Advanced details in ALSA device picker'
)
makedepends=(
  blueprint-compiler
  meson
)

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Nokse22/high-tide/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7dbf663f8a99aa6b489d3457d34ba1e9e3e4056e5d164e0ca5bcdc6d3aeb78d2')
b2sums=('900e9a319a37ef8656497e5a6541c0978e58cbb42b5550557a45cce38ed7ad2a5984bae3a061c09432daee2028b3f008e9d7d2dd4893a33e87af5136139881e4')

build() {
  arch-meson "${pkgname}-${pkgver}" build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs || :
}

package() {
  meson install -C build --destdir "$pkgdir"
}
