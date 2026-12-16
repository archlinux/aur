# Maintainer: Sqrilizz <https://github.com/Sqrilizz>

pkgname=fcp-rs
pkgver=0.1.0
pkgrel=1
pkgdesc="Fast, multi-threaded cp replacement for Linux"
arch=(x86_64)
url="https://github.com/Sqrilizz/fmv"
license=(MIT)
depends=(glibc gcc-libs)
makedepends=(rust git)
provides=(fcp)
conflicts=(fcp fcp-rs-bin)
source=("$pkgname::git+$url.git#tag=fcp-v$pkgver")
sha256sums=(SKIP)
options=(!lto)

prepare() {
  cd "$pkgname"
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p fcp-rs
}

check() {
  cd "$pkgname"
  cargo test --frozen -p fcp-rs
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/fcp -t "$pkgdir/usr/bin"
  install -Dm644 docs/fcp.1 -t "$pkgdir/usr/share/man/man1"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
