pkgname=calcbench-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Offline units, constants, formulas and a calculator for builders'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/calcbench'
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
provides=('calcbench')
conflicts=('calcbench')
options=('!debug')
_asset=calcbench-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/calcbench/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/calcbench/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('7df81f194b1f54f3484a6aeb17eb5e864e4a02f80ef1d31ecf074c39d4a8bf43')
sha256sums_aarch64=('50e1ba296f74f890913fabb16f4bb07d834cc5575444c5ddb6be261788766fa6')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 calcbench "$pkgdir/usr/bin/calcbench"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/calcbench/README.md"
    install -Dm644 skills/calcbench/SKILL.md "$pkgdir/usr/share/doc/calcbench/SKILL.md"
    for desktop in *.desktop; do
        if [ -e "$desktop" ]; then
            install -Dm644 "$desktop" "$pkgdir/usr/share/applications/$desktop"
        fi
    done
    for icon in *.png; do
        if [ -e "$icon" ]; then
            install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/512x512/apps/$icon"
        fi
    done
}
