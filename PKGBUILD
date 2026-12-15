pkgname=pica-bin
pkgver=0.2.19
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('b2d28a0037b306f8e9d0dc959a8f58455ceaf98efd4c42cee4a9f51e170846a1')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
