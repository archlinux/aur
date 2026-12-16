# Maintainer: Sqrilizz <https://github.com/Sqrilizz>

pkgname=fmv-rs
pkgver=0.4.2
pkgrel=1
pkgdesc="Fast, multi-threaded mv replacement for Linux"
arch=(x86_64)
url="https://github.com/f-toolbox/fmv"
license=(MIT)
depends=(glibc gcc-libs)
makedepends=(rust git)
provides=(fmv)
conflicts=(fmv fmv-rs-bin)
source=("$pkgname::git+$url.git#tag=v$pkgver")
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
  cargo build --frozen --release
}

check() {
  cd "$pkgname"
  cargo test --frozen
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/fmv -t "$pkgdir/usr/bin"
  install -Dm644 docs/fmv.1 -t "$pkgdir/usr/share/man/man1"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
