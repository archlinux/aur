# Maintainer: Pierre Dommerc <dommerc.pierre@gmail.com>

pkgname=milcheck
pkgver=0.3.8
pkgrel=1
pkgdesc="A CLI to get pacman mirrorlist status and the Arch Linux latest news"
arch=('x86_64')
url='https://github.com/doums/milcheck'
license=('MPL-2.0')
depends=('glibc' 'libgcc' 'openssl')
makedepends=('cargo')
options=(!debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d23ddf18026564a73e91a3be71dd6f51e181cc15d969014ed575b488dc01b6ac')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/milcheck "$pkgdir/usr/bin/milcheck"
}
