# Maintainer: Erik Vaughn <erik at evaughn dot org>

pkgname=op-cache-ng
pkgver=0.3.0
pkgrel=1
pkgdesc='A fast caching proxy for 1Password CLI op read commands (rewrite of op-cache)'
arch=('x86_64')
url='https://github.com/Erik-Vaughn/op-cache-ng'
license=('MIT')
depends=('1password-cli' 'glibc' 'libgcc')
makedepends=('cargo')
provides=('op-cache')
conflicts=('op-cache' 'op-cache-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('40df5ad7dc72c817515489a6b378508debc6cdee144f1115a5b333c266834d66')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/op-cache "$pkgdir/usr/bin/op-cache"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
  install -Dm644 docs/PROTOCOL.md "$pkgdir/usr/share/doc/$pkgname/PROTOCOL.md"
}
