# Maintainer: Neuwj <neuwj@linuxmail.org>
pkgname=ftr
pkgver=2.0.1
pkgrel=2
pkgdesc="Generates a directory tree from the current folder and can copy the result to the clipboard"
arch=('x86_64')
url="https://github.com/Neuwj-00/Foldertree"
license=('GPL3')
depends=('xclip' 'wl-clipboard' 'gcc-libs')
makedepends=('cargo')
source=("Foldertree-$pkgver.tar.gz::https://github.com/Neuwj-00/Foldertree/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('05812e4f9c434a4daa5de5d66cd8ba4e9bd28d5f78b3aa4065ec347b0f006c0f')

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
