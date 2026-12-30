# Maintainer: umceko <umutcevdetkocak@gmail.com>

pkgname=akort-design
pkgver=1.3.0
pkgrel=1
pkgdesc="Pure-Rust headless UI design engine, .fig codec, linter, and MCP server"
arch=('x86_64' 'aarch64')
url="https://github.com/akort-org/akort-design"
license=('MIT AND OFL-1.1 AND ISC')
depends=('glibc' 'libgcc')
makedepends=('rust>=1:1.100.1')
checkdepends=('noto-fonts-emoji')
optdepends=('vulkan-icd-loader: GPU-accelerated Vulkan rendering backend')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('126e50c0a49dc1216db2914a5b8a0ec9e7b9747bd819107cd504cecbc6adeaa5')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN="${RUSTUP_TOOLCHAIN:-stable}"
  export CARGO_TARGET_DIR=target
  # Full suite is GPU-bound and slow; run CPU-only --lib tests with bundled fonts.
  OPENPENCIL_FONT_DIRS="$PWD/assets/fonts" cargo test --frozen --release --lib --no-default-features
  local out
  out="$("target/release/$pkgname" --version)"
  [ "$out" = "$pkgname $pkgver" ]
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE THIRD_PARTY_NOTICES.md assets/fonts/OFL-*.txt assets/icons/Lucide-LICENSE.txt \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}
