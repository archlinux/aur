# Maintainer: Adrià Arrufat <swiftscythe at gmail dot com>

pkgname=trapezist
pkgver=0.2.0
pkgrel=1
pkgdesc='Read and edit PDFs and ebooks'
arch=('x86_64' 'aarch64')
url='https://github.com/arrufat/trapezist'
license=('AGPL-3.0-or-later')
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'libmupdf' 'pango')
makedepends=('gettext' 'git' 'pkgconf' 'zig')
# From the tag in git rather than a tarball; the checksum pins the tag's commit
source=("git+$url.git#tag=v$pkgver")
sha256sums=('0a394928a7950c4ddb05fceceaa30e792764ee3c187324879e6e049ef1db03b4')

_zig_build() {
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build \
    --system "$srcdir/$pkgname/zig-pkg" \
    -Dcpu=baseline \
    -Doptimize=ReleaseSafe \
    "$@"
}

prepare() {
  cd "$pkgname"
  # Into zig-pkg/, so build() and package() never touch the network
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build --fetch
}

build() {
  cd "$pkgname"
  _zig_build
}

package() {
  cd "$pkgname"
  DESTDIR="$pkgdir" _zig_build --prefix /usr
}
