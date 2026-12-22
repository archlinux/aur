# Maintainer: byteowlz <dev@byteowlz.com>
pkgname=sldr-bin
pkgver=0.12.2
pkgrel=1
pkgdesc="Modular Markdown presentations compiled to self-contained HTML, PDF and PowerPoint"
arch=('x86_64' 'aarch64')
url="https://github.com/byteowlz/sldr"
license=('MIT')
provides=('sldr')
conflicts=('sldr')
source_x86_64=("sldr-bin-0.12.2-x86_64.tar.gz::https://github.com/byteowlz/sldr/releases/download/v0.12.2/sldr-v0.12.2-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('44882fceed905b3d4813682956690c6d8992f081dee6f857014df39227e19fcf')
source_aarch64=("sldr-bin-0.12.2-aarch64.tar.gz::https://github.com/byteowlz/sldr/releases/download/v0.12.2/sldr-v0.12.2-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('f9bb633e74ea0f4b8c25490e62312c88619a0e4963007794e41a477240416ca7')

package() {
    cd "$srcdir"
    install -Dm755 */bin/sldr "$pkgdir/usr/bin/sldr"
    install -Dm755 */bin/sldr-server "$pkgdir/usr/bin/sldr-server"
}
