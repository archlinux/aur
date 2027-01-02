# Maintainer: Sami Ben Romdhane <beromdhane@gmail.com>
#
# Prebuilt package: nothing is compiled on the user's machine. The tarball is
# produced by ../build-release-bin.sh and attached to the release named below.
# If you host releases somewhere else (GitHub, your own server), change
# `_upstream` and the tag path in `source` — nothing else depends on the host.

_pkgname=quill
_upstream="https://github.com/samibr/quill"

pkgname=quill-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Fast, keyboard-driven terminal email client with multi-account support, conversations and a real address book (prebuilt binary)"
arch=('x86_64')
url="$_upstream"
license=('MIT')
depends=('glibc' 'gcc-libs' 'openssl' 'zlib' 'brotli' 'zstd')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
install="$pkgname.install"
options=('!strip' '!debug')

_asset="quill-$pkgver-x86_64-linux.tar.gz"
source=("$_asset::$_upstream/releases/download/v$pkgver/$_asset")
sha256sums=('39a8a118a2959ef4f0830e01bf7eafab75cff8c8f592704cbadbb7bb03166b89')

package() {
  cd "$srcdir/quill-$pkgver-x86_64-linux"

  install -Dm755 quill "$pkgdir/usr/bin/quill"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
