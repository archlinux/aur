# Maintainer: byteowlz <dev@byteowlz.com>
pkgname=sldr-bin
pkgver=0.12.1
pkgrel=1
pkgdesc="Modular Markdown presentations compiled to self-contained HTML, PDF and PowerPoint"
arch=('x86_64' 'aarch64')
url="https://github.com/byteowlz/sldr"
license=('MIT')
provides=('sldr')
conflicts=('sldr')
source_x86_64=("sldr-bin-0.12.1-x86_64.tar.gz::https://github.com/byteowlz/sldr/releases/download/v0.12.1/sldr-v0.12.1-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('834dc5990126b35d2b9db499440d3f48a973eff91d3cae9e00daed47cff356a4')
source_aarch64=("sldr-bin-0.12.1-aarch64.tar.gz::https://github.com/byteowlz/sldr/releases/download/v0.12.1/sldr-v0.12.1-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('5f9d3ce92049abfd868d12878fdbbf72da5163760624e9e908dcf77e4dcad88a')

package() {
    cd "$srcdir"
    install -Dm755 */bin/sldr "$pkgdir/usr/bin/sldr"
    install -Dm755 */bin/sldr-server "$pkgdir/usr/bin/sldr-server"
}
