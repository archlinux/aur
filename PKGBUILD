pkgname=pica-bin
pkgver=0.2.11
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('8bf1a7d68ebd7e056684c387c364cc4dbc8187d302e2db1f8ad0ce9409903ebe')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
