pkgname=cycler-bin
pkgver=0.2.3
pkgrel=1
pkgdesc='Cell-level battery cycle testing: charge, discharge and capacity measurement'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/cycler'
license=('GPL-3.0-or-later')
depends=('dbus' 'fontconfig' 'glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'systemd-libs' 'vulkan-icd-loader' 'wayland')
provides=('cycler')
conflicts=('cycler')
options=('!debug')
_asset=cycler-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/cycler/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/cycler/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('cab77e6c34dccf1b731697410b036cbdfba66cba4cc5c1ec2b4f9ed90c4f2c2d')
sha256sums_aarch64=('0d2604855a56dde5110375808af489293780175528d9afcb37fe67bb5bf63a27')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    for bin in cycler cycler-ui; do
        install -Dm755 "$bin" "$pkgdir/usr/bin/$bin"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    for desktop in *.desktop; do
        if [ -e "$desktop" ]; then
            install -Dm644 "$desktop" "$pkgdir/usr/share/applications/$desktop"
        fi
    done
    for rules in *.rules; do
        if [ -e "$rules" ]; then
            install -Dm644 "$rules" "$pkgdir/usr/lib/udev/rules.d/$rules"
        fi
    done
    for icon in *.png; do
        if [ -e "$icon" ]; then
            install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/256x256/apps/$icon"
        fi
    done
}
