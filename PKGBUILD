pkgname=ngrind-bin
pkgver=0.3.1
pkgrel=1
pkgdesc='Vanity npub and NIP-13 proof of work miner for the GPU or the CPU'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/ngrind'
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('nvidia-utils: CUDA backend')
provides=('ngrind')
conflicts=('ngrind')
options=('!debug')
_asset=ngrind-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/ngrind/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/ngrind/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('c6d0bdae4101e4cb21965eab05b5ad1add77fe26e3a67a4f25f467ef78216f6a')
sha256sums_aarch64=('be6f43dc053a971d78983d4dac9e2fd6f91e6f8bd0d65ed4a1b86d201c36817e')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    for bin in ngrind ngrind-ui; do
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
