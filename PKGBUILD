# Maintainer: Miguel Ángel López Vicente <miguel.angel.lopez.vicente at gmail dot com>

pkgname=farc
pkgver=1.4.0
pkgrel=1
pkgdesc="Blazingly fast pure-Rust FreeArc (.arc/.bin) unpacker"
arch=('x86_64')
url="https://github.com/Enn3Developer/farc"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo')
# cargo manages its own LTO (see [profile.release] in the workspace); the
# makepkg LTO flags would otherwise leak into CFLAGS and break the bundled
# zlib/zstd C sources compiled by the cc crate.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('dbd414151eebd7583ed6822ea52cecadd7fa4a7da6718b16899e8f011f1fd2fc')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo build --release --locked --bin farc
}

check() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo test --locked --workspace
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/farc -t "$pkgdir/usr/bin"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname"
}
