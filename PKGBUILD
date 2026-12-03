# Maintainer: svgaming <svgaming234@gmail.com>

pkgname=cstats
pkgver=0.12.1
pkgrel=1
pkgdesc="Command-line RetroMC/BetaMC statistics tool"
arch=(any)
url="https://github.com/svgaming234/cstats"
license=('MIT')
depends=(
	'python'
	'python-requests'
)
source=("https://github.com/svgaming234/cstats/releases/download/v${pkgver}/cstats-v${pkgver}-python.py")
sha256sums=('e3c7bd6e4bcca19f36635eef5f2f91b4786d4344f3d865a1e4ad0573cffb1486')

package() {
	install -Dm755 ./cstats-v${pkgver}-python.py "$pkgdir/usr/bin/$pkgname"
}
