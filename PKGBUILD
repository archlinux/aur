# Maintainer: Kevin McNamara (github.com/kjmcnamara1)
pkgname=rush-sh-git
_name=rush-sh
_repo=rush
pkgver=0.1.0.r0.g23eafd1
pkgrel=1
pkgdesc='Fast interactive shell written in Rust with Ruby syntax and fish-like defaults (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/kjmcnamara1/rush'
license=('MIT')
depends=('gcc-libs' 'glibc' 'ruby')
makedepends=('cargo' 'git')
provides=("$_name=${pkgver%%.r*}" "$_repo=${pkgver%%.r*}")
conflicts=("$_name" 'rush' 'rush-shell')
source=("$_repo::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_repo"
  # v0.1.0-12-gabc1234 -> 0.1.0.r12.gabc1234
  git describe --long --tags --match 'v*' | sed 's/^v//; s/\([^-]*\)-\([0-9]*\)-\(g[0-9a-f]*\)$/\1.r\2.\3/'
}

prepare() {
  cd "$_repo"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_repo"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_repo"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  cargo test --release --frozen
}

package() {
  cd "$_repo"
  install -Dm755 target/release/rush "$pkgdir/usr/bin/rush"
  install -Dm644 assets/rush.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/rush.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/rush/README.md"
  install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/rush/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
