pkgname=verdictan-bin
pkgver=0.6.97
pkgrel=1
pkgdesc='Self-hosted AI gateway and CLI for policy enforcement and provider routing'
arch=('x86_64')
options=('!strip')
url='https://verdictan.com'
license=('LicenseRef-Proprietary')
depends=('glibc' 'gcc-libs')
provides=("verdictan=$pkgver")
conflicts=('verdictan')
source=("verdictan-$pkgver-x86_64.tar.gz::https://github.com/verdictan/packages/releases/download/v0.6.97/verdictan-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('0627e1b5c596b83fb1e7ad06dea0a763f9c492a05ad4514b3b00accb81d06c36')

package() {
  cd "$srcdir/verdictan-x86_64-unknown-linux-gnu"
  install -Dm755 verdictan "$pkgdir/usr/bin/verdictan"
  install -Dm644 -t "$pkgdir/usr/share/verdictan" *.json *.md ACP-LICENSE
}
