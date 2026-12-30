pkgname=printfarm-bin
pkgver=0.2.4
pkgrel=1
pkgdesc='One window for every 3D printer: state, temperatures, progress, camera, job queue and history'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/printfarm'
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'systemd-libs' 'vulkan-icd-loader' 'wayland')
provides=('printfarm')
conflicts=('printfarm')
options=('!debug')
_asset=printfarm-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/printfarm/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/printfarm/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('865ba4e781b567c206c0269a38dbaf72909dab9faeca2c685ca29aa5d92e9b64')
sha256sums_aarch64=('771fecbccd4e642079e5426551ebd1cd17c3a3ae6d3f2aacf3fa140996f776c1')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    for bin in printfarm; do
        install -Dm755 "$bin" "$pkgdir/usr/bin/$bin"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 60-printfarm.rules "$pkgdir/usr/lib/udev/rules.d/60-printfarm.rules"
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
