# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=ente-cli
pkgver=0.4.10
pkgrel=2
pkgdesc="A Command Line Utility for exporting data from Ente."
arch=('x86_64' 'aarch64')
url="https://ente.com"
license=('GPL-3.0-or-later')
depends=(
  'dbus'
  'glibc'
  'libgcc'
  'openssl'
)
makedepends=(
  'cargo'
  'git'
)
source=("https://github.com/ente/ente/archive/refs/tags/$pkgname-v$pkgver.tar.gz")
sha256sums=('7be01e713a2f7fae4359653f4803ca0af13616c5940aac5b84001cfcb63aab7e')

prepare(){
  cd "ente-$pkgname-v$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --manifest-path rust/Cargo.toml --locked --target host-tuple
}

build() {
  cd "ente-$pkgname-v$pkgver/rust"
  CFLAGS+=" -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p "$pkgname" --bin ente

  # Generate shell completions
  for shell in bash fish zsh; do
    ./target/release/ente completion --offline --no-input "${shell}" > "ente.${shell}"
  done
}

package() {
  cd "ente-$pkgname-v$pkgver/rust"
  install -Dm755 target/release/ente -t "$pkgdir/usr/bin/"
  install -Dm644 "ente.bash" "$pkgdir/usr/share/bash-completion/completions/ente"
  install -Dm644 "ente.fish" -t "$pkgdir/usr/share/fish/vendor_completions.d/"
  install -Dm644 "ente.zsh" "$pkgdir/usr/share/zsh/site-functions/_ente"
}
