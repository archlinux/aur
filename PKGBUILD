# Maintainer: vani-tty1 <giovannirafanan609@gmail.com>
pkgname=bitrate
pkgver=0.6.1
pkgrel=2
pkgdesc="A speedtest app for Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/vani-tty1/bitrate"
license=('GPL-3.0-or-later')
options=(!debug)
depends=(
  'glib2'
  'gtk4'
  'libadwaita'
  'libepoxy'
  'libsoup3'
  'json-glib'
)
makedepends=(
  'blueprint-compiler'
  'meson'
  'ninja'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0028cbdd66b578fc3bff33a5ebaf947e2267731913f5850234088cac339944c9')


build() {
  cd "${pkgname}-${pkgver}"
  arch-meson build
  meson compile -C build
}

check() {
  cd "${pkgname}-${pkgver}"
  meson test -C build --print-errorlogs
}

package() {
  cd "${pkgname}-${pkgver}"
  meson install -C build --destdir="${pkgdir}"
}

