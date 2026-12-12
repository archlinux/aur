# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=laser
pkgver=0.5.1
pkgrel=1
pkgdesc="A simple CD ripper for the GNOME desktop."
arch=('any')
url="https://codeberg.org/andreasknoben/Laser"
license=('GPL-3.0-or-later')
depends=(
  'cd-discid'
  'cdrdao'
  'gstreamer'
  'gst-plugins-ugly'
  'gtk4'
  'libadwaita'
  'libcdio'
  'libcdio-paranoia'
  'libdiscid'
  'python-discid'
  'python-gobject'
  'python-musicbrainzngs'
  'python-pycdio'
)
makedepends=(
  'blueprint-compiler'
  'git'
  'meson'
)
source=("git+https://codeberg.org/andreasknoben/Laser.git#tag=v$pkgver")
sha256sums=('bffbd62773bff131c6fd6f2fcffe77f1089d497e344e309eb6f2b3d93d21c341')

build() {
  arch-meson Laser build
  meson compile -C build
}

check() {
  meson test -C build --no-rebuild --print-errorlogs
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"
}
