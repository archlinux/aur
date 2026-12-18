# Maintainer: Alex Ivlev <ai@itegroup.ru>
pkgname=opencode-rust
pkgver=2.5.0
pkgrel=1
pkgdesc="The open source AI coding agent, in Rust (CLI, HTTP server and ACP)"
arch=('x86_64' 'aarch64')
url="https://github.com/ivlev-dev/opencode-rust"
license=('MIT')
options=(!lto)
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('718588e571f1499074114ae783dbe0e7c2b02310ff674dcda04fed37522e73d6')

build() {
  cd "$srcdir/$pkgname-$pkgver"
  export RUSTFLAGS="-C opt-level=3 -C target-cpu=native"
  export CARGO_PROFILE_RELEASE_LTO=thin
  cargo build --release --locked --bin opencode
}

package() {
  cd "$srcdir/$pkgname-$pkgver"
  install -Dm0755 target/release/opencode "$pkgdir/usr/bin/opencode-rust"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
