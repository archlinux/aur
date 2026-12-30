pkgname=mailbench-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='A keyboard-first desktop mail client for builders'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/mailbench'
license=('GPL-3.0-only')
depends=('dbus' 'fontconfig' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'openssl-3' 'vulkan-icd-loader' 'wayland')
provides=('mailbench')
conflicts=('mailbench')
options=('!debug')
_asset=mailbench-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/mailbench/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/mailbench/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('77cc8cba80967dcd1d8362f53461e89a765a06f50a25d83c612be99c52c762ba')
sha256sums_aarch64=('6fa71fc90240fe3e0614fcc6b9f76037ad7bef955345202ab4477ea9c87360ee')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 mailbench "$pkgdir/usr/bin/mailbench"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 mailbench.desktop "$pkgdir/usr/share/applications/mailbench.desktop"
    install -Dm644 mailbench.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/mailbench.png"
}
