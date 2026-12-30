pkgname=verdictan-bin
pkgver=0.6.98
pkgrel=1
pkgdesc='Self-hosted AI gateway and CLI for policy enforcement and provider routing'
arch=('x86_64')
options=('!strip')
url='https://verdictan.com'
license=('LicenseRef-Proprietary')
depends=('glibc' 'gcc-libs')
provides=("verdictan=$pkgver")
conflicts=('verdictan')
source=("verdictan-$pkgver-x86_64.tar.gz::https://github.com/verdictan/packages/releases/download/v0.6.98/verdictan-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('a6e7c000c66719412620a45b0efb4e8959a85cf55d8e9e6387da2662994aa20a')

package() {
  cd "$srcdir/verdictan-x86_64-unknown-linux-gnu"
  install -Dm755 verdictan "$pkgdir/usr/bin/verdictan"
  install -Dm644 -t "$pkgdir/usr/share/verdictan" *.json *.md ACP-LICENSE
}
