pkgname=verdictan-bin
pkgver=0.6.99
pkgrel=1
pkgdesc='Self-hosted AI gateway and CLI for policy enforcement and provider routing'
arch=('x86_64')
options=('!strip')
url='https://verdictan.com'
license=('LicenseRef-Proprietary')
depends=('glibc' 'gcc-libs')
provides=("verdictan=$pkgver")
conflicts=('verdictan')
source=("verdictan-$pkgver-x86_64.tar.gz::https://github.com/verdictan/packages/releases/download/v0.6.99/verdictan-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('f07d6d3bea9a42d786c43ed463c54d992c4c76e9b94301c7ed2c4c53544186c3')

package() {
  cd "$srcdir/verdictan-x86_64-unknown-linux-gnu"
  install -Dm755 verdictan "$pkgdir/usr/bin/verdictan"
  install -Dm644 -t "$pkgdir/usr/share/verdictan" *.json *.md ACP-LICENSE
}
