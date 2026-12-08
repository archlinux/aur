# Maintainer: lpt <aur AT lucapetrucci DOT net>
pkgname=sequoia-keystore
pkgver='0.7.3'
pkgrel=2
pkgdesc="Sequoia's private key store server"
url='https://gitlab.com/sequoia-pgp/sequoia-keystore'
license=('LGPL-2.0-or-later')
source=(
  "git+https://gitlab.com/sequoia-pgp/sequoia-keystore.git?signed#tag=keystore/v$pkgver"
)
validpgpkeys=(
  CBCD8F030588653EEDD7E2659B7DD433F254904A  # Justus Winter <justus@sequoia-pgp.org>
  8F17777118A33DDA9BA48E62AACB3243630052D9  # Neal H. Walfield <neal@sequoia-pgp.org>
)
sha256sums=('710f220d91512530d89326a40ef44684066eddecf0dba80ecd1a24ba08c65fff')
arch=('x86_64')
depends=('glibc' 'libgcc' 'sqlite' 'openssl' 'libcrypto.so')
makedepends=('cargo' 'capnproto' 'pkgconf' 'clang')

prepare() {
  cd "$pkgname"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --no-default-features --features crypto-openssl
}

check() {
  # cd "$pkgname"

  # export RUSTUP_TOOLCHAIN=stable
  # cargo test --frozen --no-default-features --features crypto-openssl
  true
}

package() {
  cd "$pkgname"

  install -Dm0755 target/release/sequoia-keystore -t "$pkgdir/usr/lib/sequoia/"
  install -Dm0644 sequoia-keystore.service -t "$pkgdir/usr/lib/systemd/user/"
}
