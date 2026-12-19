# Maintainer: Adrià Arrufat <swiftscythe at gmail dot com>

pkgname=trapezist
pkgver=0.5.0
pkgrel=1
pkgdesc='Read and edit PDFs and ebooks'
arch=('x86_64' 'aarch64')
url='https://github.com/arrufat/trapezist'
license=('AGPL-3.0-or-later')
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'libmupdf' 'openssl' 'pango')
makedepends=('gettext' 'git' 'pkgconf' 'zig')
optdepends=('opensc: Sign with smart cards and ID cards, such as the DNIe (enable pcscd.socket)'
            'ccid: Use USB smart card readers')
# From the tag in git rather than a tarball; the checksum pins the tag's commit
source=("git+$url.git#tag=$pkgver")
sha256sums=('18bf9208b2bd0aed4455873e704bd6a597263936e1c065cbfe8d45efe674b554')

_zig_build() {
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build \
    --system "$srcdir/$pkgname/zig-pkg" \
    -Dcpu=baseline \
    -Dpie=true \
    -Doptimize=fast \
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
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
