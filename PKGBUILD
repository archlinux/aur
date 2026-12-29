# Maintainer: vani-tty1 <giovannirafanan609@gmail.com>
pkgname=bitrate
pkgver=0.7.0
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
  'libsoup3'
  'json-glib'
)
makedepends=(
  'blueprint-compiler'
  'meson'
  'ninja'
)

source=("$pkgname::git+https://github.com/vani-tty1/bitrate.git#tag=v${pkgver/[a-z]/.&}")
sha256sums=('862c39756c89aa0f2b9b0fa01744dcda42e6c9b6ebd436fe5aa108ffa146fb39')

prepare() {
  cd $pkgname
}

build() {
  arch-meson $pkgname build
  meson compile -C build
}

check() {
  meson test -C build --print-errorlogs
}

package() {
  meson install -C build --no-rebuild --destdir="${pkgdir}"
}

