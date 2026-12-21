# Maintainer: byteowlz <dev@byteowlz.com>
pkgname=sldr-bin
pkgver=0.12.0
pkgrel=1
pkgdesc="Modular markdown presentations powered by slidev"
arch=('x86_64' 'aarch64')
url="https://github.com/byteowlz/sldr"
license=('MIT')
provides=('sldr')
conflicts=('sldr')
source_x86_64=("sldr-bin-0.12.0-x86_64.tar.gz::https://github.com/byteowlz/sldr/releases/download/v0.12.0/sldr-v0.12.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('a838c263822c5f6853f9abef103080775c12b653b8e9ec858fba8f4bd7d79f23')
source_aarch64=("sldr-bin-0.12.0-aarch64.tar.gz::https://github.com/byteowlz/sldr/releases/download/v0.12.0/sldr-v0.12.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('a7009a66c66841d008337c86e4f8724b4e91250fc30b6563c7f1244f24f16847')

package() {
    cd "$srcdir"
    install -Dm755 */bin/sldr "$pkgdir/usr/bin/sldr"
    install -Dm755 */bin/sldr-server "$pkgdir/usr/bin/sldr-server"
}
