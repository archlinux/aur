pkgname=naskh
pkgver=0.2.3
pkgrel=1
pkgdesc='Correct Arabic text out of PDF files, even when the file records the wrong letters'
arch=('x86_64')
url='https://github.com/bilarabiya/naskh'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a4c7d6e2c861a32c0d98a0c4f84696dfc217a3a86e418d25126aacf6e0f5f8ef')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin naskh
}

check() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/naskh -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE NOTICES.txt SOURCES.md LICENSES/* -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
