# Maintainer: Alex Ivlev <ai@itegroup.ru>
pkgname=opencode-rust
pkgver=2.5.4
pkgrel=1
pkgdesc="The open source AI coding agent, in Rust (CLI, HTTP server and ACP)"
arch=('x86_64' 'aarch64')
url="https://github.com/ivlev-dev/opencode-rust"
license=('MIT')
options=(!lto)
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('fefccdfa6610e8e2fd20d8992ec2511d0467df86fee5947bc1baf69cbf52908e')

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
