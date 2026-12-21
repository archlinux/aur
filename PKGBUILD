pkgname=rowtrail-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='Local read-only visual explorer for SQLite databases'
arch=('x86_64')
url='https://github.com/juacker/rowtrail'
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('glib2: open browsers through GIO on supported desktops'
            'qtxdg-tools: discover the default browser on LXQt')
provides=("rowtrail=$pkgver")
conflicts=('rowtrail')
options=('!strip' '!debug')
source=("rowtrail-$pkgver-linux-x86_64.tar.gz::$url/releases/download/v$pkgver/rowtrail-linux-x86_64.tar.gz")
sha256sums=('a9de0ead625db4c260817d0891b1b5cdead721db5054f154c8a54f29cefe36c7')

package() {
  install -Dm755 rowtrail "$pkgdir/usr/bin/rowtrail"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  cp -r --no-preserve=ownership notices "$pkgdir/usr/share/licenses/$pkgname/"
}
