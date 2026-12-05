# Contributor: Andrew Rabert <ar nullsum.net>

pkgname=kwinctrl
pkgver=0.2.0
pkgrel=1
pkgdesc="KWin CLI Control"
url="https://github.com/andrewrabert/kwinctrl"
depends=()
makedepends=('cargo')
options=(!lto)
license=('MIT')
arch=('aarch64' 'x86_64')
source=("$pkgname-$pkgver.tar.gz::https://github.com/andrewrabert/$pkgname/archive/v$pkgver.tar.gz")
sha256sums=('ae23e370e46e3c703124235aa1bf6d887d3b50eb775fcdc806b922b6b3744c88')

build() {
  cd "$pkgname-$pkgver"

  cargo build --release --locked
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/kwinctrl" "$pkgdir/usr/bin/kwinctrl"
}
