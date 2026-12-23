# Maintainer: Neuwj <neuwj@linuxmail.org>
pkgname=ftr
pkgver=2.0.0
pkgrel=2
pkgdesc="Generates a directory tree from the current folder and can copy the result to the clipboard"
arch=('x86_64')
url="https://github.com/Neuwj-00/Foldertree"
license=('GPL3')
depends=('xclip' 'wl-clipboard' 'gcc-libs')
makedepends=('cargo')
source=("Foldertree-$pkgver.tar.gz::https://github.com/Neuwj-00/Foldertree/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('c946b7311513ebbabfc8b8e4de62989beb0c31ac34e926049b3389c7a416d8de')

build() {
  cd "Foldertree-$pkgver"
  RUSTFLAGS="-C target-cpu=x86-64-v3" cargo build --release --locked --all-features --target-dir=target
}

package() {
  cd "Foldertree-$pkgver"
  install -Dm 755 target/release/$pkgname -t "$pkgdir/usr/bin"
  install -Dm 644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm 644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
