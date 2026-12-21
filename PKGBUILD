pkgname=coldbench-bin
pkgver=0.3.3
pkgrel=1
pkgdesc='Bitcoin wallet for hardware signers: Jade, Coldcard and Trezor'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/coldbench'
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libusb' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'systemd-libs' 'vulkan-icd-loader' 'wayland')
provides=('coldbench')
conflicts=('coldbench')
options=('!debug')
_asset=coldbench-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/coldbench/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/coldbench/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('3d5f04583f9bc77d74d3c575ce4d77a48afda5e2fb5d367f9bbabd774f8477d0')
sha256sums_aarch64=('59c47ac4a63522378e22c361955d4289e39962f3a7c966ed9504fb79c74a1a92')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 coldbench "$pkgdir/usr/bin/coldbench"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 60-coldbench.rules "$pkgdir/usr/lib/udev/rules.d/60-coldbench.rules"
    install -Dm644 coldbench.desktop "$pkgdir/usr/share/applications/coldbench.desktop"
    install -Dm644 coldbench.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/coldbench.png"
}
