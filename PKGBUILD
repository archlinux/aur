pkgname=pica-bin
pkgver=0.2.15
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('c4cd82d035159f309a0c0e14fb749352aa74be136377c4e0df60f28a51ab8794')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
