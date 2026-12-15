pkgname=pica-bin
pkgver=0.2.17
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('8d30abcd9e46ca3f772e661c89c7a6263e7209f66172778cd2ed95496e364d2e')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
