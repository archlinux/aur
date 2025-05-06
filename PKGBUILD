# Maintainer: DreamMaoMao <maoopzopaasnmakslpo@gmail.com>

_commit=d0e022beae04734203d5d53272dc705a88d9b91e

pkgname=mprop
pkgver=r1.d0e022b
pkgrel=1
pkgdesc='Interactive client inspector for the Mango Wayland compositor'
arch=('any')
url='https://github.com/mangowm/mprop'
license=('MIT')
depends=('jq' 'slurp')
source=("$pkgname-$pkgver.tar.gz::https://github.com/mangowm/mprop/archive/${_commit}.tar.gz")
sha256sums=('c43988845f2463fcf81723a7ca32898a7384738a0b0ae727cc76871e50e4df04')

package() {
	cd "$srcdir/${pkgname}-${_commit}"
	install -Dm755 mprop "$pkgdir/usr/bin/mprop"
}
