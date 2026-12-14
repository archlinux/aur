pkgname=pica-bin
pkgver=0.2.4
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('0eb50eb8f5d9aeada1ace4ec6005266e849b5b9242694fc015c0f853040b66d9')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
