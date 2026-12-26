# Maintainer: tiziodcaio <d dot bass05 at pm dot me>
# Contributor: Yuuki Rika <yvvki@duck.com>

pkgname=vale-ls
pkgver=0.6.2
pkgrel=1
pkgdesc='An implementation of the Language Server Protocol (LSP) for the Vale command-line tool.'
arch=(any)
url='https://github.com/vale-cli/vale-ls'
license=(MIT)
depends=(bzip2
	glibc
	libgcc
	vale)
makedepends=(cargo)

_pkgsrc=$pkgname-$pkgver
source=("$_pkgsrc.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
b2sums=('78190660a16be1589fcccc9cb55b755dc2e041f0222b6118e08819d4039f8a92f4daffe5df928c1029d9d95fd67fd1b314f40d04cdbc9d0296437b4eb04dca41')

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
  cargo build --frozen --release
}

check() {
  cd $_pkgsrc
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen
}

package() {
  cd $_pkgsrc
  install -Dm755 "target/release/vale-ls" -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
