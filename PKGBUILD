# Maintainer: svgaming <svgaming234@gmail.com>

pkgname=cstats
pkgver=0.13.0
pkgrel=2
pkgdesc="Command-line RetroMC/BetaMC statistics tool"
arch=(any)
url="https://github.com/svgaming234/cstats"
license=('MIT')
depends=(
	'python'
	'python-requests'
)
source=("https://github.com/svgaming234/cstats/releases/download/v${pkgver}/cstats-v${pkgver}-python.py")
sha256sums=('2e1731308a66d345b00a2a323c66ec2d550ebed6cd6af3390faa9b9f8502723a')

package() {
	install -Dm755 ./cstats-v${pkgver}-python.py "$pkgdir/usr/bin/$pkgname"
}
