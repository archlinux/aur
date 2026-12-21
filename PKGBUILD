# Maintainer: byteowlz <dev@byteowlz.com>
pkgname=skdlr-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Cross-platform task scheduler CLI"
arch=('x86_64' 'aarch64')
url="https://github.com/byteowlz/skdlr"
license=('MIT')
provides=('skdlr')
conflicts=('skdlr')
depends=('gcc-libs')
source_x86_64=("skdlr-bin-0.4.0-x86_64.tar.gz::https://github.com/byteowlz/skdlr/releases/download/v0.4.0/skdlr-v0.4.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('5f6af3d0aedfb0a56be29b190bed57fe69567f897a46a069a8f6ff0e595a32f3')
source_aarch64=("skdlr-bin-0.4.0-aarch64.tar.gz::https://github.com/byteowlz/skdlr/releases/download/v0.4.0/skdlr-v0.4.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('687d4996b8e7144f7dff00e867931198381f85275a0fc40b4b60d60ac6bdf167')

package() {
    cd "$srcdir"
    install -Dm755 */bin/skdlr "$pkgdir/usr/bin/skdlr"
    install -Dm755 */bin/skdlr-api "$pkgdir/usr/bin/skdlr-api"
    install -Dm755 */bin/skdlr-mcp "$pkgdir/usr/bin/skdlr-mcp"
    install -Dm755 */bin/skdlr-service "$pkgdir/usr/bin/skdlr-service"
    install -Dm755 */bin/skdlr-tui "$pkgdir/usr/bin/skdlr-tui"
}
