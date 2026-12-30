pkgname=thermview-bin
pkgver=0.1.5
pkgrel=1
pkgdesc='Radiometric thermal image viewer: IRG, Hikmicro, DJI and FLIR files'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/thermview'
license=('GPL-3.0-or-later')
depends=(gcc-libs glibc libglvnd libx11 libxcb libxcursor libxi libxkbcommon libxkbcommon-x11 libxrandr mesa vulkan-icd-loader wayland)
provides=('thermview')
conflicts=('thermview')
options=('!debug')
source_x86_64=("thermview-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/thermview/releases/download/v$pkgver/thermview-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("thermview-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/thermview/releases/download/v$pkgver/thermview-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('08ccba2e980dc0db680567a53c95898358c997d5bdb2b966f438b706581800c2')
sha256sums_aarch64=('7e1c47684df99b11a4a7d956b5fa20dd1fcdecd0140129406757779a7186eb4d')

package() {
    cd "$srcdir/thermview-$CARCH-unknown-linux-gnu"
    install -Dm755 thermview "$pkgdir/usr/bin/thermview"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 thermview.desktop "$pkgdir/usr/share/applications/thermview.desktop"
    install -Dm644 thermview.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/thermview.png"
}
