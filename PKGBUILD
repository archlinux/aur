pkgname=pica-bin
pkgver=0.2.22
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('139b475c05793f27751ea921bacc8950d47e128a6706836bf6e657fc41788fc4')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
