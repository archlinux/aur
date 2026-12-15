# Maintainer: mellen <mellen@heatsync.org>

pkgname=viquest
pkgver=1.0.0
pkgrel=1
pkgdesc='a dungeon made of text, walked with real vi keys'
arch=('x86_64' 'aarch64')
url='https://github.com/mellen9999/viquest'
license=('MIT')
depends=('glibc')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e6fda6a16128ce3e752c85bba93d55827b5a30ab056bf591e4b015cee5464653')

build() {
  cd "$pkgname-$pkgver"
  make release
}

# the binary replays its own whole world before it is packed. the vim answers the full tests read are not in the tarball
check() {
  cd "$pkgname-$pkgver"
  build/release/viquest --selfcheck
}

package() {
  cd "$pkgname-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
}
