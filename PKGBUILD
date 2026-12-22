# Maintainer: benji.7z <benji.zauner at gmail dot com>
pkgname=miau
pkgver=0.1.0
pkgrel=1
pkgdesc="Prints a random cat image to your terminal using chafa"
arch=('x86_64' 'aarch64')
url="https://github.com/Benji7z/miau"
license=('MIT')
depends=('chafa' 'gcc-libs' 'glibc')
makedepends=('cargo')
conflicts=('miau')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('SKIP')

prepare() {
  cd "miau-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "miau-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "miau-$pkgver"
  install -Dm755 target/release/miau "$pkgdir/usr/bin/miau"
  install -Dm644 -t "$pkgdir/usr/share/miau/" assets/*
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
