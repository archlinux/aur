pkgname=antenna-toolbox-bin
pkgver=0.2.4
pkgrel=1
pkgdesc='Antenna modelling, NanoVNA control and radio path planning'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/antenna-toolbox'
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'systemd-libs' 'vulkan-icd-loader' 'wayland')
provides=('antenna-toolbox')
conflicts=('antenna-toolbox')
options=('!debug')
_asset=antenna-toolbox-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/antenna-toolbox/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/antenna-toolbox/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('c48379333d18151d1c35f5b384ff749f3c4e4c794b441379c7e4483a2baa85ab')
sha256sums_aarch64=('34752f345c7017f168ebb46c6680e1aa9ac5d9a17c0e3dc1d7a11719d5d5090a')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    for bin in antenna-toolbox; do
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
