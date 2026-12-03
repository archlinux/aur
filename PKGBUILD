# Maintainer: Nico <d3sox at protonmail dot com>
pkgname=tunnelto
pkgver=0.2.1
pkgrel=1
pkgdesc="Expose your local web server to the internet with a public URL"
arch=('x86_64' 'aarch64')
url="https://tunnelto.dev/"
license=('MIT')
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
# ring's C code built with GCC LTO cannot be linked by rust-lld
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('01700d10b2f77011535a53fba4628fd815aff77287f42e99f02fbb1aa10991ca')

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

package() {
  cd "$pkgname-$pkgver"
  # tunn is the new command name, tunnelto is kept upstream as an alias
  install -Dm755 target/release/tunn target/release/tunnelto -t "$pkgdir/usr/bin"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
