pkgname=pica-bin
pkgver=0.2.18
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('62a4c2b33086fede4023ee07de29b78e1628ff35d03786715f075df22545870f')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
