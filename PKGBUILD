pkgname=pica-bin
pkgver=0.2.25
pkgrel=1
pkgdesc='Direct Magpie and local agent configuration CLI'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only')
depends=('glibc' 'gcc-libs')
provides=('pica')
conflicts=('pica')
source=("pica-$pkgver.tar.gz::$url/releases/download/cli-v$pkgver/pica-linux-x86_64.tar.gz")
sha256sums=('90d24136de3f148bc0270cf817f2cddc7f896fc5abf2be0f4791566afe9cbc58')

package() {
    install -Dm755 pica "$pkgdir/usr/bin/pica"
}
