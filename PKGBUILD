pkgname=tvbench-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Ad-free media centre with a modern home screen and many media sources (desktop build)'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/tvbench'
license=('MIT')
depends=('glibc' 'gcc-libs' 'alsa-lib' 'vulkan-icd-loader' 'systemd-libs' 'glib2' 'xkeyboard-config' 'dav1d' 'gnutls' 'libxml2-legacy')
optdepends=('vulkan-radeon: Vulkan driver for AMD GPUs'
            'vulkan-intel: Vulkan driver for Intel GPUs'
            'nvidia-utils: Vulkan driver for NVIDIA GPUs'
            'vulkan-swrast: Vulkan software rendering')
provides=('tvbench')
conflicts=('tvbench')
options=('!debug')
_asset=tvbench-$pkgver
source_x86_64=("$_asset-linux-x86_64.tar.gz::https://github.com/v0l/tvbench/releases/download/v$pkgver/$_asset-linux-x86_64.tar.gz")
source_aarch64=("$_asset-linux-aarch64.tar.gz::https://github.com/v0l/tvbench/releases/download/v$pkgver/$_asset-linux-aarch64.tar.gz")
sha256sums_x86_64=('9c30275d58cb00a0bbb3e7dfa86472dd8c30bf6621ae75caa5a234532c827b32')
sha256sums_aarch64=('0c8d04e34629a2b23e5404debe2cb9f492f8717d964c6ff84757e4bb38afa2e8')

package() {
    cd "$srcdir/$_asset"
    for bin in tvbench tvbench-bench; do
        install -Dm755 "$bin" "$pkgdir/usr/lib/tvbench/$bin"
        install -dm755 "$pkgdir/usr/bin"
        ln -s "/usr/lib/tvbench/$bin" "$pkgdir/usr/bin/$bin"
    done
    for lib in lib/*.so.*; do
        install -Dm644 "$lib" "$pkgdir/usr/lib/tvbench/$lib"
    done
    for preset in bench/*.toml; do
        install -Dm644 "$preset" "$pkgdir/usr/share/tvbench/bench/$(basename "$preset")"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 COPYING.LGPLv2.1 "$pkgdir/usr/share/licenses/$pkgname/COPYING.LGPLv2.1"
    install -Dm644 THIRD_PARTY_LICENSES "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES"
}
