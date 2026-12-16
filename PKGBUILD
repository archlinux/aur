# Maintainer: Sqrilizz <https://github.com/Sqrilizz>

pkgname=frm-rs
pkgver=0.1.0
pkgrel=1
pkgdesc="Fast, safe multi-threaded rm replacement for Linux"
arch=(x86_64)
url="https://github.com/f-toolbox/frm"
license=(MIT)
depends=(glibc gcc-libs)
makedepends=(rust git)
provides=(frm)
conflicts=(frm frm-rs-bin)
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
  install -Dm755 target/release/frm -t "$pkgdir/usr/bin"
  install -Dm644 docs/frm.1 -t "$pkgdir/usr/share/man/man1"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
