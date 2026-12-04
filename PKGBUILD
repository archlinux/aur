# Maintainer: Clemens Brunner <clemens.brunner@gmail.com>

pkgname=kymo-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Viewer for large EEG and MEG recordings (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/cbrnr/kymo"
license=('BSD-3-Clause')
# Loaded at run time rather than linked: Vulkan for wgpu, the window system for winit, the
# desktop portal for file dialogs.
depends=('libgcc' 'glibc' 'hicolor-icon-theme' 'libxkbcommon' 'vulkan-icd-loader'
         'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'xdg-desktop-portal')
optdepends=('vulkan-driver: GPU rendering (mesa or the vendor driver provide one)')
provides=('kymo')
conflicts=('kymo')
# The release binary is stripped already.
options=('!strip' '!debug')
# ${pkgver} with braces: the updater then bumps pkgver= and leaves the URLs as they are.
source_x86_64=("https://github.com/cbrnr/kymo/releases/download/v${pkgver}/kymo-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("https://github.com/cbrnr/kymo/releases/download/v${pkgver}/kymo-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('21c5c97e7cc0be6d672a44c018df69fd1254e29607894cd6f253d1b084df4e75')
sha256sums_aarch64=('2ed863736be8b6e61a2946a3105a1e476da26dc2fb4398a57ca96b4438060672')

package() {
    # The release names arm64 what Arch names aarch64.
    local _arch=$CARCH
    [[ $CARCH == aarch64 ]] && _arch=arm64
    cd "kymo-$pkgver-linux-$_arch"
    install -Dm755 kymo "$pkgdir/usr/bin/kymo"
    cp -r --no-preserve=ownership share "$pkgdir/usr/"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
