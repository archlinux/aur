# Maintainer: Muhtasham Nawr al-Mahmud <muhtaseem2005@gmail.com>
# This file is .github/aur/metastore-rs/PKGBUILD in the repository of metastore-rs.
# Each release replaces the one on AUR.
pkgname=metastore-rs
pkgver=0.3.0
pkgrel=1
pkgdesc='Save, compare and restore file permissions, owners, ACLs and xattrs, with or without Git'
arch=(x86_64 aarch64)
url='https://github.com/mnalmahmud/metastore-rs'
license=(MIT)
depends=(glibc libgcc)
makedepends=(cargo)
checkdepends=(git)
optdepends=('git: use the hooks')
conflicts=(metastore) # another program with the same command
source=("https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('8a42bd4627e48a9f37b6c880223bca4f07a536b3d17aa5bc5a52dadbbf1e75bc')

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
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
  cp -R docs examples "$pkgdir/usr/share/doc/$pkgname"
}
