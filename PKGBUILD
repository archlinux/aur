# Maintainer: Henrik Bernhardt <57109108+Henriklmao@users.noreply.github.com>
pkgname=headset-tui-bin
pkgver=1.1.0_2
pkgrel=1
pkgdesc='Waybar integration for HeadsetControl with an interactive TUI (pre-built binary)'
arch=('x86_64')
url='https://github.com/Henriklmao/headset-tui'
license=('GPL3')
depends=('headsetcontrol')
provides=('headset-tui')
conflicts=('headset-tui' 'headset-tui-git')
source=(
    "$pkgname-$pkgver::https://github.com/Henriklmao/headset-tui/releases/download/v1.1.0-2/headset-tui-v1.1.0-2-x86_64-linux-gnu"
    "headset-tui.desktop::https://github.com/Henriklmao/headset-tui/releases/download/v1.1.0-2/headset-tui.desktop"
    "headset-tui.png::https://github.com/Henriklmao/headset-tui/releases/download/v1.1.0-2/headset-tui.png"
    "headset-tui.svg::https://github.com/Henriklmao/headset-tui/releases/download/v1.1.0-2/headset-tui.svg"
)
sha256sums=('fe061f37a8fcf2892413965a11c07073cb3ef874bb32a5020b40635723947032' '916ccf1d770cae3454457774ba998d07ff4f9e9ce88996ae599f2560ddff7516' 'f0222b3190d49cc4b637ec8bd19622dea810df53ce47d5a7a1e967b4a6ecd2a8' 'a237542dd076f7f8a77ffff8315b67499cdd2ef339c00a8cbbaea987720a9cb2')

package() {
    cd "$srcdir"
    install -Dm755 "$pkgname-$pkgver" "$pkgdir/usr/bin/headset-tui"
    install -Dm644 "headset-tui.desktop" "$pkgdir/usr/share/applications/headset-tui.desktop"
    install -Dm644 "headset-tui.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/headset-tui.png"
    install -Dm644 "headset-tui.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/headset-tui.svg"
}
