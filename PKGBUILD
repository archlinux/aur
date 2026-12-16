pkgname=pica-bin
pkgver=0.2.20
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('9c94de88849305e7b6ff4a194d2efd2d3c6aa7eac81264d7dd9f8f917cef94ca')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
