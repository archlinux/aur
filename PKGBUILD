# Maintainer: Cristo Cola <hello@argyrolabs.com>
pkgbase=textembly
pkgname=(textembly textembly-window)
pkgver=0.2.0
pkgrel=1
pkgdesc="Tiny, fast plain-text editor written in x86-64 assembly"
arch=(x86_64)
url="https://github.com/cristocola/textembly"
license=(Apache-2.0)
makedepends=(nasm fltk)
checkdepends=(python)
source=("$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('0b57cae3050928ff092d169c238bc07d569bafbaa82c8a94e009558cdba24665')

build() {
  cd "$pkgbase-$pkgver"
  # The Makefile has no CXXFLAGS hook, so pass the distribution flags through CXX.
  make textembly textembly-window CXX="${CXX:-c++} $CPPFLAGS $CXXFLAGS"
}

check() {
  cd "$pkgbase-$pkgver"
  make check
}

package_textembly() {
  depends=(glibc)
  cd "$pkgbase-$pkgver"
  install -Dm755 textembly "$pkgdir/usr/bin/textembly"
  install -Dm644 textembly.desktop "$pkgdir/usr/share/applications/textembly.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

package_textembly-window() {
  pkgdesc="Tiny, fast plain-text editor written in x86-64 assembly (FLTK window)"
  depends=(glibc gcc-libs fltk)
  cd "$pkgbase-$pkgver"
  install -Dm755 textembly-window "$pkgdir/usr/bin/textembly-window"
  sed -e 's|^Name=Textembly$|Name=Textembly Window|' \
      -e 's|^Exec=.*|Exec=textembly-window -- %f|' \
      -e 's|^Terminal=true$|Terminal=false|' \
      textembly.desktop | install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/textembly-window.desktop"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
