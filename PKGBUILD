# Maintainer: Iyán Méndez Veiga <me (at) iyanmv (dot) com>
pkgname=sts
pkgver=3.2.8
pkgrel=1
pkgdesc="Improved version of the NIST Statistical Test Suite (STS)"
url=https://github.com/arcetri/sts
arch=(x86_64)
license=(Unlicense)
depends=(fftw)
source=(https://github.com/arcetri/$pkgname/archive/refs/tags/$pkgver.tar.gz)
b2sums=('a55a0b4f5bdde451ae3de9972eb86211e770694d549f2d07dca41859e2e00a38ed2b961c4b01fea7ac415440eeea9e05a015212000101c6dabff7787bfd82770')

build() {
    cd $pkgname-$pkgver
    make
}

package() {
    cd $pkgname-$pkgver
    make DESTBINDIR="${pkgdir}"/usr/bin install
}
