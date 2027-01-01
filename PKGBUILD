pkgname=verdictan-bin
pkgver=0.6.109
pkgrel=1
pkgdesc='Self-hosted AI gateway and CLI for policy enforcement and provider routing'
arch=('x86_64')
options=('!strip')
url='https://verdictan.com'
license=('LicenseRef-Proprietary')
depends=('glibc' 'gcc-libs')
provides=("verdictan=$pkgver")
conflicts=('verdictan')
source=("verdictan-$pkgver-x86_64.tar.gz::https://github.com/verdictan/packages/releases/download/v0.6.109/verdictan-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('55c621c626f2124eaf3bf01e13850d3f1e81a683fba6c35720f71ed0b692e47c')

package() {
  cd "$srcdir/verdictan-x86_64-unknown-linux-gnu"
  install -Dm755 verdictan "$pkgdir/usr/bin/verdictan"
  install -Dm644 -t "$pkgdir/usr/share/verdictan" *.json *.md ACP-LICENSE
}
