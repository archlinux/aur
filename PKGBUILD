# Maintainer: byteowlz <dev@byteowlz.com>
pkgname=sx-search-bin
pkgver=2.6.0
pkgrel=1
pkgdesc="Multi-engine web search from the command line"
arch=('x86_64' 'aarch64')
url="https://github.com/byteowlz/sx"
license=('MIT')
provides=('sx')
conflicts=('sx' 'sx-search')
source_x86_64=("sx-search-bin-2.6.0-x86_64.tar.gz::https://github.com/byteowlz/sx/releases/download/v2.6.0/sx-v2.6.0-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f7d879425cd09646f084c58e5a34c129477ffd56bce97aa1108ce733929a39e5')
source_aarch64=("sx-search-bin-2.6.0-aarch64.tar.gz::https://github.com/byteowlz/sx/releases/download/v2.6.0/sx-v2.6.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('5c334d50bbbedfc729490f456b14e2a7b7ad01cd3e69e1765958dc29790c2964')

package() {
    cd "$srcdir"
    install -Dm755 */bin/sx "$pkgdir/usr/bin/sx"
}
