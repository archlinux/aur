# Maintainer: Adrià Arrufat <swiftscythe at gmail dot com>

pkgname=trapezist-git
pkgver=0.3.0.r2.gd2cc81b
pkgrel=1
pkgdesc='Read and edit PDFs and ebooks'
arch=('x86_64' 'aarch64')
url='https://github.com/arrufat/trapezist'
license=('AGPL-3.0-or-later')
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'libmupdf' 'pango')
makedepends=('gettext' 'git' 'pkgconf' 'zig')
provides=('trapezist')
conflicts=('trapezist')
source=("trapezist::git+$url.git")
sha256sums=('SKIP')

_zig_build() {
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build \
    --system "$srcdir/trapezist/zig-pkg" \
    -Dcpu=baseline \
    -Doptimize=fast \
    "$@"
}

pkgver() {
  cd trapezist
  git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd trapezist
  # Into zig-pkg/, so build() and package() never touch the network
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build --fetch
}

build() {
  cd trapezist
  _zig_build
}

package() {
  cd trapezist
  DESTDIR="$pkgdir" _zig_build --prefix /usr
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
