# Maintainer: Muhtasham Nawr al-Mahmud <https://github.com/mnalmahmud>
pkgname=metastore-rs
pkgver=0.1.0
pkgrel=1
pkgdesc='Save, compare and restore file metadata, also with Git'
arch=(x86_64 aarch64)
url='https://github.com/mnalmahmud/metastore-rs'
license=(GPL-2.0-only)
depends=(glibc libgcc)
makedepends=(cargo)
checkdepends=(git)
optdepends=('git: use the example hooks')
conflicts=(metastore) # the C program has the same command, but other options
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('916911f75ee5669a1238a871fa269941c21f42074a5a1f2fa52731b8877cce12')

# Not the version that rust-toolchain.toml pins, for those who use rustup.
export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  cargo build --frozen --release
}

check() {
  cd "$pkgname-$pkgver"
  # The others fail in containers, which hide some metadata.
  cargo test --frozen --release --lib --test commands
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 -t "$pkgdir/usr/bin" target/release/metastore
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md DEVELOPMENT.md AUTHORS
  cp -R examples "$pkgdir/usr/share/doc/$pkgname"
}
