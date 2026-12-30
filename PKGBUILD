# Maintainer: Denis Kopin <deng@lixun.app>
pkgname=lixun-semantic
pkgver=0.7.13
pkgrel=1
pkgdesc="Lixun semantic sidecar worker: dense-vector hybrid retrieval via fastembed + LanceDB"
arch=('x86_64')
url="https://lixun.app"
license=('MIT OR Apache-2.0')
options=(!debug !lto)
depends=("lixun=$pkgver" 'gcc-libs' 'xz' 'libheif')
makedepends=('cargo' 'clang' 'cmake' 'protobuf')
_commit=0a714ab0e77128901f52cc64131e39f9a7ffc1bf
source=("lixun-$pkgver.tar.gz::https://github.com/dengkeping/lixun/archive/$_commit.tar.gz")
sha256sums=('1ff3673a6f9a2e74cdd5096a593583b2dc9bff6a3812c20a5beb24356b5337c7')

prepare() {
  cd "$srcdir/lixun-$_commit"
  export CARGO_TARGET_DIR="$srcdir/target"
  cargo fetch --locked
}

build() {
  cd "$srcdir/lixun-$_commit"
  export CARGO_TARGET_DIR="$srcdir/target"
  export CARGO_TARGET_X86_64_UNKNOWN_LINUX_GNU_LINKER=/usr/bin/gcc
  unset RUSTFLAGS CARGO_ENCODED_RUSTFLAGS
  cargo clean
  cargo build --release --frozen -p lixun-semantic-worker
}

package() {
  cd "$srcdir/lixun-$_commit"
  install -Dm755 "$srcdir/target/release/lixun-semantic-worker" \
    "$pkgdir/usr/lib/lixun/lixun-semantic-worker"

  install -Dm644 LICENSE-MIT     "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE  "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}
