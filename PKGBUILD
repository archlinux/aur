pkgname=ngrind-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Vanity npub and NIP-13 proof of work miner for the GPU or the CPU'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/ngrind'
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs')
optdepends=('nvidia-utils: CUDA backend')
provides=('ngrind')
conflicts=('ngrind')
options=('!debug')
_asset=ngrind-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/ngrind/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/ngrind/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('0ec8624c8c7c6252c8af8f0ed5a265549ecf0af95aeb729dbdc676499e8e81a7')
sha256sums_aarch64=('87f8ee5810ee68b03e74064299266aaea46aca8d6f39a3e635e69bd626d911b1')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    for bin in ngrind ngrind-ui; do
        install -Dm755 "$bin" "$pkgdir/usr/bin/$bin"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    for desktop in *.desktop; do
        if [ -e "$desktop" ]; then
            install -Dm644 "$desktop" "$pkgdir/usr/share/applications/$desktop"
        fi
    done
    for icon in *.png; do
        if [ -e "$icon" ]; then
            install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/256x256/apps/$icon"
        fi
    done
}
