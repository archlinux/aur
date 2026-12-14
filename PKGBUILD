pkgname=pica-bin
pkgver=0.2.6
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('6785130a7fb935fc4dd2383a7265cd7f304ff890b98f47b6b0f71bbf63c6c7f6')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
