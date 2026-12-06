#Maintainer: Rongbo <wurongbo2012@hotmail.com>

pkgname=hipify-perl
pkgver=10.2
pkgrel=1
pkgdesc="A perl-based script that heavily uses regular expressions, that is automatically generated from hipify-clang."
arch=(any)
url=https://github.com/ROCm/HIPIFY
license=('MIT')
depends=(perl)
source=("${url}/archive/refs/tags/therock-${pkgver}.tar.gz")
sha256sums=('083b962e3ac5f917c3135cc61e2c1a8e733d70f0cf8c38560ed1a616b1f60a4b')

package() {
    cd ${srcdir}/HIPIFY-therock-${pkgver}
    install -Dm755 bin/hipify-perl $pkgdir/usr/bin/hipify-perl
}
