# Maintainer: mellen <mellen@heatsync.org>

pkgname=viquest
pkgver=1.1.5
pkgrel=1
pkgdesc='a dungeon made of text, walked with real vi keys'
arch=('x86_64' 'aarch64')
url='https://github.com/mellen9999/viquest'
license=('MIT')
depends=('glibc')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4afc602873ba47ec0241a3aed82feca06a340780f5241fed262e58a38b875bc7')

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
