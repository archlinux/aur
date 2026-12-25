# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
pkgname=sts
pkgver=3.3.0
pkgrel=1
pkgdesc="Improved version of the NIST Statistical Test Suite (STS)"
url=https://github.com/arcetri/sts
arch=(x86_64)
license=(Unlicense)
depends=(fftw)
source=(https://github.com/arcetri/$pkgname/archive/refs/tags/$pkgver.tar.gz)
b2sums=('17306773128b13eebc6a0347a6c0f6b51e8ffe0e76c1f97bfd384c9711640f59494f91daa4c713a862ee5841a4f899a07fc32144f2e9d3182c9bafdec981355d')

build() {
    cd $pkgname-$pkgver
    make sts
}

package() {
    cd $pkgname-$pkgver
    install -Dm755 sts "$pkgdir"/usr/bin/sts
}
