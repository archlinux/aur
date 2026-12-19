pkgname=pica-bin
pkgver=0.2.21
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('b88afa94167d996b98900ea53a194b9c4bb06edd493a3e48acc62bf127dc6944')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
