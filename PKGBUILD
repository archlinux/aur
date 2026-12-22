# Maintainer: Cristo Cola <hello@argyrolabs.com>
pkgname=textembly
pkgver=0.4.0
pkgrel=1
pkgdesc="Blazing fast plain text editor with an x86-64 assembly file core"
arch=(x86_64)
url="https://github.com/cristocola/textembly"
license=(Apache-2.0)
depends=(glibc libgcc libstdc++ fltk)
makedepends=(nasm)
checkdepends=(python)
optdepends=('xdg-utils: make Textembly the default app with xdg-mime')
replaces=(textembly-window)
conflicts=(textembly-window)
install=textembly.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6882c0d4b7fe883f86d5241cf8efd08611c6f686d59ad8985c4ff21b54ffb14d')

build() {
  cd "$pkgname-$pkgver"
  make textembly
}

check() {
  cd "$pkgname-$pkgver"
  make check
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 textembly "$pkgdir/usr/bin/textembly"
  install -Dm644 textembly.desktop "$pkgdir/usr/share/applications/textembly.desktop"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE NOTICE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
