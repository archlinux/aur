pkgname=radio-tool-bin
pkgver=0.6.2
pkgrel=1
pkgdesc='Read, write and inspect amateur radio firmware and codeplug files'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/radio_tool'
license=('GPL-3.0-or-later')
depends=('dbus' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
provides=('radio_tool')
conflicts=('radio_tool')
options=('!debug')
_asset=radio_tool-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/radio_tool/releases/download/v$pkgver/radio_tool-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/radio_tool/releases/download/v$pkgver/radio_tool-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('a0fef536e5d4e1600667b05c68b4f02605ca66b244901f876899b38eb4d02888')
sha256sums_aarch64=('baf3e7f763c63d562ae4c834be4c5f886764c84a01e51ad09dd9fd1459cb0028')

package() {
    cd "$srcdir/radio_tool-$CARCH-unknown-linux-gnu"
    for bin in radio_tool radio_tool-ui; do
        install -Dm755 "$bin" "$pkgdir/usr/bin/$bin"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 99-radio-tool.rules "$pkgdir/usr/lib/udev/rules.d/99-radio-tool.rules"
    install -Dm644 radio_tool.desktop "$pkgdir/usr/share/applications/radio_tool.desktop"
    install -Dm644 icon-256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/radio_tool.png"
}
