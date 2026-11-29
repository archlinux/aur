# Maintainer: Olivier Sobrie <olivier@sobrie.be>
pkgname=switchtop
pkgver=1.0.0
pkgrel=1
pkgdesc='top-like per-port bandwidth monitor for SNMP-enabled switches'
arch=('any')
url='https://github.com/oso/switchtop'
license=('GPL-2.0-or-later')
depends=('python' 'net-snmp' 'iputils')
optdepends=('avahi: mDNS discovery of switches')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('895c260f0beb7de3a6e7a217b9e1cb6b25046dfbc71171c06df372831a8cdeed')

package() {
	cd "$pkgname-$pkgver"
	make DESTDIR="$pkgdir" PREFIX=/usr install
}
