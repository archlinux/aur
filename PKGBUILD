pkgname=pica-bin
pkgver=0.2.26
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/cli-v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('bd63fd855ff93bb00e351a0aca46bd8edd04741fe4a5c44aa759c956985cc3e0')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
