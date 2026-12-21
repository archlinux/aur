pkgname=pica-bin
pkgver=0.2.23
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('cc797f4800d2bc4e362f6d253da23f6f57c20f6f5d2923db7cc7f4f161aa10b8')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
