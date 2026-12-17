# Maintainer: Sebastien Rousseau <sebastienrousseau@users.noreply.github.com>
pkgname=standards-sync
pkgver=0.0.23
pkgrel=1
pkgdesc='Keep the code standards in sync without losing edits'
arch=('any')
url='https://github.com/sebastienrousseau/standards'
license=('Apache-2.0 OR MIT')
depends=('python' 'git')
source=("standards-sync-0.0.23-unix.tar.gz::https://github.com/sebastienrousseau/standards/releases/download/v0.0.23/standards-sync-0.0.23-unix.tar.gz")
sha256sums=('e4381d3bddd5adb4c078e2f0d533226c8d2dcbbbb8ead657a659abe085ef1868')

package() {
  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr"
  cp -a bin share "$pkgdir/usr/"
}
