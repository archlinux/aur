# Maintainer: Pierre Dommerc <dommerc.pierre@gmail.com>

pkgname=bato
pkgver=0.3.2
pkgrel=1
pkgdesc='A program to send battery level notifications'
arch=('x86_64')
url='https://github.com/doums/bato'
license=('MPL-2.0')
depends=('glibc' 'libgcc' 'systemd-libs')
makedepends=('cargo')
options=(!debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2f1ba0d748f5d5fb97f56dc2dc298818160546c25b48f410916d5c5ce87f8586')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/bato "$pkgdir/usr/bin/bato"
  install -Dm644 bato.toml "$pkgdir/usr/share/bato/bato.toml"
}

