

pkgname=uutils-grep
pkgver=0.2.0
pkgrel=2
pkgdesc="Rust implementation of grep"
arch=('x86_64')
url=https://github.com/uutils/grep
license=('MIT')
depends=(libgcc oniguruma)
makedepends=(pkgconf rust)
source=("${url}/archive/refs/tags/${pkgver}.tar.gz")
b2sums=('d2c71188c277be144c5e66c1fb908738072d3275cb301b510a813a222f475d2710d26b6bf2f6bafce8025162059b3de216402373f448b63a37cec8b8055a60a0')

build(){
  cd grep-$pkgver
  cargo build --release
}

package() {
  cd grep-$pkgver
  install -Dm755 target/release/grep "$pkgdir"/usr/bin/uu-grep
  install -Dm644 "LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
}
