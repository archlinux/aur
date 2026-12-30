# Maintainer: Kevin McNamara (github.com/kjmcnamara1)
pkgname=rush-sh
_repo=rush
pkgver=0.1.0
pkgrel=1
pkgdesc='Fast interactive shell written in Rust with Ruby syntax and fish-like defaults'
arch=('x86_64' 'aarch64')
url='https://github.com/kjmcnamara1/rush'
license=('MIT')
depends=('gcc-libs' 'glibc' 'ruby')
makedepends=('cargo')
provides=("$_repo=$pkgver")
conflicts=('rush' 'rush-shell')
source=("$_repo-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('4bde58a8ebb9caf6a661c8720e9a6793080d15ac1c5f28f34ea43b940ec35326')

prepare() {
  cd "$_repo-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_repo-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_repo-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --release --frozen
}

package() {
  cd "$_repo-$pkgver"
  install -Dm755 target/release/rush "$pkgdir/usr/bin/rush"
  install -Dm644 assets/rush.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rush.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/rush/README.md"
  install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/rush/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
