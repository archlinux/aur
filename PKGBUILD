# Maintainer: Frederik Schwan <freswa at archlinux dot org>

pkgname=rust_ledger
pkgver=0.8.0
pkgrel=2
pkgdesc='Rust implementation of ledger, the command line accounting tool'
arch=('x86_64')
url='https://github.com/ebcrowder/rust_ledger'
license=('GPL3')
depends=('glibc' 'libgcc')
makedepends=('cargo')
source=("https://github.com/ebcrowder/rust_ledger/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz"
        'prettytable-0.10.patch')
b2sums=('b6b42bb52f289736d7d791bff8b41bb83062505a8d1a04b0fc099359f6edcd621de266279bf4cc8ab623641500c3b71cec32c0ba618eed326780e898adf36d42'
        '7ecc7fb0c7d93ce0fcdaccc9b2ded0563d9c82f9ae8b9f872d056890f522746acc16c4314616fb81a55f7ef5a0f219e754d3cff5b7deb95a2b5a4306835e56dc')

prepare() {
  cd ${pkgname}-${pkgver}
  # Fix table-printing crashes with current Rust while keeping dependencies locked.
  patch -Np1 -i "${srcdir}/prettytable-0.10.patch"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd ${pkgname}-${pkgver}
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

check() {
  cd ${pkgname}-${pkgver}
  export RUSTUP_TOOLCHAIN=stable
  cargo test --frozen -- --test-threads 1
}

package() {
  cd ${pkgname}-${pkgver}
  install -Dm755 target/release/${pkgname} -t "${pkgdir}"/usr/bin
}
