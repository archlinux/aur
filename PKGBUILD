pkgname=inverterbench-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Read and configure Victron VE.Bus inverters and chargers over an MK2 or MK3 interface'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/inverterbench'
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
provides=('inverterbench')
conflicts=('inverterbench')
options=('!debug')
_asset=inverterbench-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/inverterbench/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/inverterbench/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4f89ed7c120250d6b1c54675b01960a63d8e7fc77a435e45f10eb01d84fd1839')
sha256sums_aarch64=('d62e14e2c4bb7afc5e906fcf178209d656d81eb77146f181349b04e55f7f499c')

package() {
    install -Dm755 "$srcdir/$_asset-$CARCH-unknown-linux-gnu/inverterbench" "$pkgdir/usr/bin/inverterbench"
    install -Dm644 "$srcdir/$_asset-$CARCH-unknown-linux-gnu/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/$_asset-$CARCH-unknown-linux-gnu/inverterbench.desktop" "$pkgdir/usr/share/applications/inverterbench.desktop"
}
