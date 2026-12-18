pkgname=coldbench-bin
pkgver=0.3.2
pkgrel=1
pkgdesc='Bitcoin wallet for hardware signers: Jade, Coldcard and Trezor'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/coldbench'
license=('GPL-3.0-or-later')
depends=(glibc systemd-libs libusb)
provides=('coldbench')
conflicts=('coldbench')
options=('!debug')
_asset=coldbench-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/coldbench/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/coldbench/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('256752bf8cb7881ea8140775c2a3dfd2fe63b036ef0842abe585bbf52a766a70')
sha256sums_aarch64=('4fcb56db85e4d198b1b31b964ce8c37afeca0bd2e2c5c0966f992811859f9016')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 coldbench "$pkgdir/usr/bin/coldbench"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 60-coldbench.rules "$pkgdir/usr/lib/udev/rules.d/60-coldbench.rules"
    install -Dm644 coldbench.desktop "$pkgdir/usr/share/applications/coldbench.desktop"
    install -Dm644 coldbench.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/coldbench.png"
}
