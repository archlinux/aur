pkgname=pica-bin
pkgver=0.2.1
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('827082df48b693f2ce65509030a4d177f1e1f06d4d4f379ce21c50d740a08533')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
