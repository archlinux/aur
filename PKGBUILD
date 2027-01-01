# Maintainer: qxb3 <qxbthree@gmail.com>
pkgname=tarpi
pkgver=0.28.3
pkgrel=1
pkgdesc="Roleplay from the command line."
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/qxb3/tarpi"
license=('MIT')
depends=('glibc' 'gcc-libs')
makedepends=('cargo')
conflicts=('tarpi-bin')
source=("tarpi-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('ebaa4f7f852beeab1b091af2c2ebc3e2c641cd2d0eeaecf903ae4380a963fb33')

build() {
  cd "tarpi-$pkgver"
  export CARGO_HOME="$srcdir/.cargo"
  # Arch's rustc defaults to lld, which drops ring's native asm archive at
  # link time (undefined ring_core_* symbols) under fat LTO; bfd (the
  # linker upstream rustc defaults to) links it correctly.
  export RUSTFLAGS="${RUSTFLAGS} -C link-arg=-fuse-ld=bfd"
  # makepkg's CFLAGS/CPPFLAGS are for C packages; ring's C/asm build
  # inherits them through the cc crate and produces broken objects
  # (undefined ring_core_* symbols at link time). Rust ignores them.
  unset CFLAGS CPPFLAGS
  cargo build --release --locked
}

check() {
  cd "tarpi-$pkgver"
  export CARGO_HOME="$srcdir/.cargo"
  export RUSTFLAGS="${RUSTFLAGS} -C link-arg=-fuse-ld=bfd"
  unset CFLAGS CPPFLAGS
  cargo test --release --locked
}

package() {
  cd "tarpi-$pkgver"
  install -Dm755 target/release/tarpi "$pkgdir/usr/bin/tarpi"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
