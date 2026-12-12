pkgname=pica-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('f6011db5d17160352878806b5327a81836adac56d551e1b50ce9cba001dedb48')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
