# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

_pkgname="nmail"
pkgname="$_pkgname-bin"
pkgver=5.19.2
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

sha256sums_x86_64=('1da821db251151a112df4de7fca150c7b18fe43fee676a0f0ddd3adbece60d0b')
sha256sums_aarch64=('673e946a84977b88b706092e36592578c1961cfe7094f2208a718d6a85dffd81')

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
