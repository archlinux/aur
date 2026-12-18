# Maintainer: Alex Ivlev <ai@itegroup.ru>
pkgname=opencode-rust
pkgver=2.5.5
pkgrel=1
pkgdesc="The open source AI coding agent, in Rust (CLI, HTTP server and ACP)"
arch=('x86_64' 'aarch64')
url="https://github.com/ivlev-dev/opencode-rust"
license=('MIT')
options=(!lto)
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('2d7ce430c130e28ff9f2f52991cca3298f08dacfd7d3ba9674adf0bb2bfb1567')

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
