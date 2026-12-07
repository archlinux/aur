# Maintainer: byteowlz <dev@byteowlz.com>
pkgname=scrpr
pkgver=1.5.0
pkgrel=1
pkgdesc="A fast CLI for extracting main content from websites"
arch=('x86_64' 'aarch64')
url="https://github.com/byteowlz/scrpr"
license=('MIT')
conflicts=('scrpr-bin')
source_x86_64=("scrpr-1.5.0-x86_64.tar.gz::https://github.com/byteowlz/scrpr/releases/download/v1.5.0/scrpr-v1.5.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('5a5bf2892cc57650442a4bb4c597831c976f63d868498d345709c5d47ad281c1')
source_aarch64=("scrpr-1.5.0-aarch64.tar.gz::https://github.com/byteowlz/scrpr/releases/download/v1.5.0/scrpr-v1.5.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('9055dfe38fd7775cdc53a3ff2f52b4a6ccf92a7ee58b48e7a56f5079cd76693a')

package() {
    cd "$srcdir"
    install -Dm755 */bin/scrpr "$pkgdir/usr/bin/scrpr"
}
