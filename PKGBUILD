# Maintainer: tiziodcaio <d dot bass05 at pm dot me>

pkgname=ortie
pkgver=3.1.0
pkgrel=1
pkgdesc='CLI to manage OAuth tokens with pimalaya'
arch=(any)
url='https://github.com/pimalaya/ortie'
license=(MIT)
depends=(bzip2
	glibc
	gcc-libs)
makedepends=(cargo)

_pkgsrc=$pkgname-$pkgver
source=("$_pkgsrc.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('dfd558b6cdeae412d8dd0c2c8bf0c7a45a3ab9536de973876a65e99732cc31df72b4ead9c82e6a1297027ff583b46410995e1a1c977785cff5e1f194bb8a8d2c')

prepare() {
  cd $_pkgsrc
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  CFLAGS+=' -ffat-lto-objects'
  cd $_pkgsrc
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export OPENSSL_NO_VENDOR=1
  export ZSTD_SYS_USE_PKG_CONFIG=1
  cargo build --frozen --release --all-features
}

check() {
  cd $_pkgsrc
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd $_pkgsrc
  install -Dm755 "target/release/ortie" -t "$pkgdir/usr/bin/"
}
