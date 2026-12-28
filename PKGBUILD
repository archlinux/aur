pkgname=agentee-bin
pkgver=0.6.0
pkgrel=1
pkgdesc='Electronic design for agents: boards, schematics and layouts as plain TOML, checked and drawn by a CLI, MCP server and viewer'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/agentee'
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
provides=('agentee')
conflicts=('agentee')
options=('!debug')
_asset=agentee-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/agentee/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/agentee/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('d328dab5b0d0d3679fb6afbfb5e92df0d3dff693659ef8d24740f923d6df4b68')
sha256sums_aarch64=('1d0fbaf5955c1a8840001f54b2d44e96a45ed4bcd359e7d7f266ab63905ff014')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    for bin in agentee; do
        install -Dm755 "$bin" "$pkgdir/usr/bin/$bin"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -d "$pkgdir/usr/share/agentee"
    cp -r skills "$pkgdir/usr/share/agentee/"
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
