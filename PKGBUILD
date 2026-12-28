# Maintainer: Mario Finelli <mario at finel dot li>

pkgname=drydock
pkgver=1.4.3
pkgrel=1
pkgdesc="A live TUI dashboard for a fleet of git repos"
arch=(x86_64)
url=https://github.com/yetidevworks/drydock
license=(MIT)
makedepends=(cargo)
checkdepends=(git)
depends=(glibc libgcc)
options=(!lto)
source=($pkgname-$pkgver.tar.gz::$url/archive/v$pkgver/$pkgname-$pkgver.tar.gz)
sha256sums=('06a716f95e0f0a33674088e8bc6a5c94d96ede7386d231fe42a4426ddbdb3f53')

prepare() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd $pkgname-$pkgver
  export RUSTUP_TOOLCHAIN=stable
  cargo test --all --release --frozen
}

package() {
  cd $pkgname-$pkgver
  install -Dm0755 target/release/drydock "$pkgdir/usr/bin/drydock"
  install -Dm0644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm0644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
  install -Dm0644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# vim: set ts=2 sw=2 et:
