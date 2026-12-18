# Maintainer: gilcu3
# Contributor: gilcu3

pkgname=olean-export
pkgver=0.9.1
pkgrel=1
pkgdesc="Read Lean 4 .olean files and emit lean4export-compatible NDJSON for kernel checkers"
arch=('x86_64')
url="https://github.com/sdiehl/olean-export"
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4e8c46d8d6c068153ccf001d33c9eed606d4495ac65091830096720cfbc497fe')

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
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md CHANGELOG.md docs/BLEAN.md -t "$pkgdir/usr/share/doc/$pkgname"
}
