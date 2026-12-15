# Maintainer: Adam Wahab <awahab@busy.beaver.llc>
_name=pi-rust
pkgname=$_name-git
pkgver=r1882.b25c8bce
pkgrel=1
pkgdesc="Drop-in Rust port of the pi coding agent harness."
arch=(x86_64 aarch64)
url="https://github.com/yannelli/$_name"
license=(MIT)
makedepends=(cargo
             git
             gcc)
options=(!lto)
conflicts=($_name pi)
source=("git+$url.git")
sha256sums=('SKIP')

prepare() {
  cd "$srcdir/$_name"
  cargo fetch --locked --target host-tuple
}

pkgver() {
  cd "$srcdir/$_name"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$srcdir/$_name"
  cargo build --frozen --release --bin pi
}

package() {
  cd "$srcdir/$_name"
  install -Dm0755 target/release/pi "$pkgdir/usr/bin/pi"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$_name/LICENSE"
}
