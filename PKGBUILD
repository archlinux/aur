# SPDX-License-Identifier: GPL-3.0-or-later
# Maintainer: Mehdi <mah.fat@gmail.com>
# For the AUR. libghostty-vt is the pinned archive in the source tree
# (packaging/libghostty-vt), installed privately in /usr/lib/flickterm.
pkgname=flickterm
pkgver=0.1.4
pkgrel=1
pkgdesc='Fast, modern terminal'
arch=('x86_64' 'aarch64')
url='https://github.com/mfat/flickterm'
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later' 'MIT' 'OFL-1.1')
depends=('gtk4' 'libadwaita' 'libpeas-2' 'gtk4-layer-shell' 'pango' 'libx11' 'glib2')
makedepends=('meson' 'gobject-introspection')
checkdepends=('desktop-file-utils' 'appstream' 'python')
optdepends=('python-gobject: plugins in Python')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
# The AUR's copy has the checksum (.github/workflows/packages.yml).
sha256sums=('d83503f22f78d7b0d0d86b088f0c9817fa9dda6abcbcd94abe9d27687d91cbd3')

build() {
  cd "$pkgname-$pkgver"
  sh scripts/fetch-libghostty-vt.sh "$srcdir/ghostty-vt"
  export PKG_CONFIG_PATH="$srcdir/ghostty-vt/lib/pkgconfig"
  arch-meson . build -Dplugins=enabled
  meson compile -C build
}

check() {
  cd "$pkgname-$pkgver"
  meson test -C build --no-suite gui --print-errorlogs
}

package() {
  cd "$pkgname-$pkgver"
  meson install -C build --destdir "$pkgdir"
  rm -f "$pkgdir/usr/lib/$pkgname/libflickterm-plugin-1.so"
}
