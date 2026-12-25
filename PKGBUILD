pkgname=tvbench-bin
pkgver=0.1.3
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
sha256sums_x86_64=('c13b1067568b0dd1621c09a3bd2a144a523c70349ad13abab5bd94cc6cb85454')
sha256sums_aarch64=('090caf69d00bc45055807a8bae16451bc4ec1f1225c278b182eb296f08abc81b')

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
