# Maintainer: Clemens Brunner <clemens.brunner@gmail.com>

pkgname=mathgui-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Worksheet calculator for engineering and science (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/cbrnr/mathgui"
# The fonts it embeds are under the OFL.
license=('BSD-3-Clause' 'OFL-1.1')
# Loaded at run time rather than linked: Vulkan for wgpu, the window system for winit, the
# desktop portal for file dialogs.
depends=('libgcc' 'glibc' 'hicolor-icon-theme' 'libxkbcommon' 'vulkan-icd-loader'
         'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'xdg-desktop-portal')
optdepends=('vulkan-driver: GPU rendering (mesa or the vendor driver provide one)')
provides=('mathgui')
conflicts=('mathgui')
# The release binary is stripped already.
options=('!strip' '!debug')
# ${pkgver} with braces: the updater then bumps pkgver= and leaves the URLs as they are.
source_x86_64=("https://github.com/cbrnr/mathgui/releases/download/v${pkgver}/mathgui-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("https://github.com/cbrnr/mathgui/releases/download/v${pkgver}/mathgui-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('2905d279f1f2e0e94d0738b242775777fbcd7ff2ba83352ed2f3f74c37baf845')
sha256sums_aarch64=('a092497333f710796444a90b4f9ee09d108ac1e42d9456e92ef4ff348f14fb0b')

package() {
    # The release names arm64 what Arch names aarch64.
    local _arch=$CARCH
    [[ $CARCH == aarch64 ]] && _arch=arm64
    cd "mathgui-$pkgver-linux-$_arch"
    install -Dm755 mathgui "$pkgdir/usr/bin/mathgui"
    cp -r --no-preserve=ownership share "$pkgdir/usr/"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 STIXTwo-OFL.txt "$pkgdir/usr/share/licenses/$pkgname/STIXTwo-OFL.txt"
}
