# Maintainer: Olivier Sobrie <olivier@sobrie.be>
pkgname=switchtop
pkgver=1.1.0
pkgrel=1
pkgdesc='top-like per-port bandwidth monitor for SNMP-enabled switches'
arch=('any')
url='https://github.com/oso/switchtop'
license=('GPL-2.0-or-later')
depends=('python' 'net-snmp' 'iputils')
optdepends=('avahi: mDNS discovery of switches')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('f5977886967b070ca64f8a2c43a830ecc541d3211d5ddc685252ae3c3c5f9fa6')

package() {
	cd "$pkgname-$pkgver"
	make DESTDIR="$pkgdir" PREFIX=/usr install
}
