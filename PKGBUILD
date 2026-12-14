pkgname=pica-bin
pkgver=0.2.7
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('f7ecef61b5b53ab5741e7ce73dbe293c1b4799c9199f4a932807daa1762fe0b6')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
