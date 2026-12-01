# Maintainer: byteowlz <dev@byteowlz.com>
pkgname=sldr-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="Modular markdown presentations powered by slidev"
arch=('x86_64' 'aarch64')
url="https://github.com/byteowlz/sldr"
license=('MIT')
provides=('sldr')
conflicts=('sldr')
source_x86_64=("sldr-bin-0.11.0-x86_64.tar.gz::https://github.com/byteowlz/sldr/releases/download/v0.11.0/sldr-v0.11.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('523460645f706d87c5c791aa0a7a64205b2020d9b27d9da5353f45585c949d8d')
source_aarch64=("sldr-bin-0.11.0-aarch64.tar.gz::https://github.com/byteowlz/sldr/releases/download/v0.11.0/sldr-v0.11.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('12c4bc9ffc55a4982a4bdcea3e83dbd1a55b4bf2e61136e12084a8377772687b')

package() {
    cd "$srcdir"
    install -Dm755 */bin/sldr "$pkgdir/usr/bin/sldr"
    install -Dm755 */bin/sldr-server "$pkgdir/usr/bin/sldr-server"
}
