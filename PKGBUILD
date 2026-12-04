# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

_pkgname="nchat"
pkgname="$_pkgname-bin"
pkgver=5.20.39
pkgrel=1
pkgdesc="Terminal-based messaging client for Linux and macOS with Telegram, WhatsApp and Signal support (prebuilt)"
url="https://github.com/d99kris/nchat"
license=('MIT')
arch=('x86_64' 'aarch64')
provides=("${_pkgname}")
conflicts=("${_pkgname}")

depends=(
  'file'
  'python'
)

source_x86_64=("https://github.com/d99kris/nchat/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64-glibc.tar.gz")
source_aarch64=("https://github.com/d99kris/nchat/releases/download/v$pkgver/$_pkgname-$pkgver-linux-arm64-glibc.tar.gz")

sha256sums_x86_64=('05ae80934f145de49ad7dce6dcfb64b19ba7a9cb834b86efb3b76872b8182490')
sha256sums_aarch64=('8733c3d197c56e0e68b9ee9f373aa7745a1fd033ff6e006f04ed63cbc3c53f79')

package() {
  local _dir="$_pkgname-$pkgver-linux-${CARCH/aarch64/arm64}-glibc"

  install -d "$pkgdir/usr/bin"
  install -d "$pkgdir/usr/share/man/man1"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -d "$pkgdir/usr/share/doc/$pkgname"

  install -m755 "$srcdir/$_dir/bin/nchat" "$pkgdir/usr/bin/"
  install -m644 "$srcdir/$_dir/share/man/man1/nchat.1" "$pkgdir/usr/share/man/man1/"
  install -m644 "$srcdir/$_dir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/"
  install -m644 "$srcdir/$_dir/THIRD_PARTY_LICENSES" "$pkgdir/usr/share/licenses/$pkgname/"
  install -m644 "$srcdir/$_dir/share/doc/nchat/"* "$pkgdir/usr/share/doc/$pkgname/"
}
