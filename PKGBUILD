pkgname=pica-bin
pkgver=0.2.2
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('56dfb3c416c803089a6101288ad0dbf48cd898e67f749794789cb1c0c3b4542a')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
