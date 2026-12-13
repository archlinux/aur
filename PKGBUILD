pkgname=pica-bin
pkgver=0.2.3
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('54fb2e07cdb5b731b59b45249c6ae159895dce38521ec63be85641ca132f0add')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
