pkgname=pica-bin
pkgver=0.2.5
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('4991134da763289c64f2d01a43ceda063c12d74897eef3fffb18ca10458c937f')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
