pkgname=pica-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('335e37aab107fd888ec8e1a10489280772ddb9312ad3eb17441d9df95100210e')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
