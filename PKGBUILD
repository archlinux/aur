# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

_pkgname="nmail"
pkgname="$_pkgname-bin"
pkgver=5.18.25
pkgrel=1
pkgdesc="Terminal-based email client for Linux and macOS with IMAP and SMTP support (prebuilt)"
url="https://github.com/d99kris/nmail"
license=('MIT')
arch=('x86_64' 'aarch64')
provides=("${_pkgname}")
conflicts=("${_pkgname}")

depends=(
  'file'
  'python'
)

optdepends=(
  'w3m: HTML email rendering and viewing'
  'pandoc: HTML to text and Markdown to HTML conversion'
  'lynx: fallback HTML viewer'
  'elinks: fallback HTML viewer'
  'discount: Markdown to HTML conversion (fallback to pandoc)'
  'aspell: spell checking composed messages'
  'ispell: alternative spell checker'
)

source_x86_64=("https://github.com/d99kris/nmail/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64-glibc.tar.gz")
source_aarch64=("https://github.com/d99kris/nmail/releases/download/v$pkgver/$_pkgname-$pkgver-linux-arm64-glibc.tar.gz")

sha256sums_x86_64=('a482c0df56db4c492d87df1822b3f23a355ea61299ce85727d107a4b3621a260')
sha256sums_aarch64=('8a6e2de63d02657b858db1a6d94642af99546043daa8d56abf680bc5a454c5d0')

package() {
  local _dir="$_pkgname-$pkgver-linux-${CARCH/aarch64/arm64}-glibc"

  install -d "$pkgdir/usr/bin"
  install -d "$pkgdir/usr/share/man/man1"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -d "$pkgdir/usr/share/doc/$pkgname"

  install -m755 "$srcdir/$_dir/bin/nmail" "$pkgdir/usr/bin/"
  install -m644 "$srcdir/$_dir/share/man/man1/nmail.1" "$pkgdir/usr/share/man/man1/"
  install -m644 "$srcdir/$_dir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/"
  install -m644 "$srcdir/$_dir/THIRD_PARTY_LICENSES" "$pkgdir/usr/share/licenses/$pkgname/"
  install -m644 "$srcdir/$_dir/share/doc/nmail/"* "$pkgdir/usr/share/doc/$pkgname/"
}
