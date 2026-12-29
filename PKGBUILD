# Maintainer: ohli <olifriedrich at gmail dot com>
# Previous maintainer: MiguVT <contacto@miguvt.com>
# Previous maintainer: Dråfølin <derg@drafolin.ch>

pkgname=high-tide
pkgver=1.21.0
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
sha256sums=('453b49b64917cbd0b18c170f2eca15eba4e66f1e773c632aa1905049e33d2678')
b2sums=('67e0973d9c5eaedb84602cb74f66634ec5d0b24e82471900e444eaa2a61b5e677cc681adee06c1189cae2fcc6233a37b24a50983ea2da822ab2805403e58f7d4')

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
