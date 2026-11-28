# Maintainer: Valentin Lukyanets <valikluks95@gmail.com>
pkgname=sppy-server
pkgver=0.4.0
pkgrel=1
pkgdesc="Server for sppy, synchronized video watching with friends (headless room server)"
arch=('x86_64')
url="https://github.com/vlukyanets/sppy"
license=('MIT OR Apache-2.0')
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
options=('!lto' '!debug')
source=("sppy-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('82157a258bfa3fc4d83f000385b4e27f2f3673da7ee772652418fd50472e52d3')

prepare() {
  cd "sppy-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "sppy-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/"
  cargo build --frozen --profile dist -p sppy-server-cli
}

package() {
  cd "sppy-$pkgver"
  install -Dm755 target/dist/sppy-server -t "$pkgdir/usr/bin/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
