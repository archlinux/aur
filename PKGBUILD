pkgname=kashf
pkgver=0.1.1
pkgrel=1
pkgdesc='Makes scanned Arabic PDF files searchable'
arch=('x86_64')
url='https://github.com/bilarabiya/kashf'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc')
makedepends=('cargo')
options=('!debug' '!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('dd440c018eb022032dc0db4ca28822bea892f092deb8a26642616246f6ffabba')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin kashf
}

check() {
  cd "$pkgname-$pkgver"
  target/release/kashf --version
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/kashf -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE NOTICES.txt SOURCES.md LICENSES/* -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
