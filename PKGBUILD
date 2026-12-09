# Maintainer: Adrià Arrufat <swiftscythe at gmail dot com>

pkgname=trapezist
pkgver=0.1.0
pkgrel=1
pkgdesc='Read and edit PDFs and ebooks'
arch=('x86_64' 'aarch64')
url='https://github.com/arrufat/trapezist'
license=('AGPL-3.0-or-later')
depends=('cairo' 'glib2' 'glibc' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'libmupdf' 'pango')
makedepends=('gettext' 'git' 'pkgconf' 'zig')
# From the tag in git rather than a tarball; the checksum pins the tag's commit
source=("git+$url.git#tag=v$pkgver")
sha256sums=('7fe829536fe52104405791c3544e640d77acca335f286bef4b0a3302bcc60060')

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
