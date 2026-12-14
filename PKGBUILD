pkgname=pica-bin
pkgver=0.2.8
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('29336d711e4344140eb49fff0d22149b0fa622fa40e66caf53c991ef003b06b9')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
