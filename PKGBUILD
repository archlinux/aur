pkgname=mailbench-bin
pkgver=0.2.1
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
sha256sums_x86_64=('d320c374f8478cc5548068ed840dab4a15d84c405c0ac913106ba25362c863df')
sha256sums_aarch64=('b5ecc17f56c66a3dd2a80ff961afb0b730ff698ff2407aaf0a3fb8f59ff075d4')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 mailbench "$pkgdir/usr/bin/mailbench"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 mailbench.desktop "$pkgdir/usr/share/applications/mailbench.desktop"
    install -Dm644 mailbench.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/mailbench.png"
}
