pkgname=vehiclebench-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Vehicle diagnostic tool for OBD-II, UDS and KWP2000 adapters'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/vehiclebench'
license=('GPL-3.0-or-later')
depends=('dbus' 'glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
provides=('vehiclebench')
conflicts=('vehiclebench')
options=('!debug')
_asset=vehiclebench-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/vehiclebench/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/vehiclebench/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('9003573f7c54f2fa60cae1d9dbfccafb250036a1c0fde4729d1d9958ad9ed4e2')
sha256sums_aarch64=('0124a772f4b5c77543f295053ee4b9aaa9540106357d9252a0ee643c3281d660')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    for bin in vehiclebench vehiclebench-app elm-sim; do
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
