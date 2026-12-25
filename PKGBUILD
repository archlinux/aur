# Maintainer: Henrik Bernhardt <57109108+Henriklmao@users.noreply.github.com>
pkgname=headset-tui
pkgver=1.2.0
pkgrel=1
pkgdesc='Waybar integration for HeadsetControl with an interactive TUI'
arch=('x86_64')
url='https://github.com/Henriklmao/headset-tui'
license=('GPL3')
depends=('headsetcontrol')
makedepends=('git' 'rust')
conflicts=('headset-tui-bin' 'headset-tui-git')
source=("$pkgname-$pkgver.tar.gz::https://github.com/Henriklmao/headset-tui/archive/refs/tags/v1.2.0.tar.gz")
sha256sums=('4bb407a1c9333de0d6d55fd7770d03652f171cd2357e2b438780066ccdb4db0b')

build() {
    cd "$srcdir/headset-tui-1.2.0"
    export CARGO_TARGET_DIR="$srcdir/target"
    cargo build --release --locked
}

package() {
    cd "$srcdir/headset-tui-1.2.0"
    install -Dm755 "$srcdir/target/release/headset-tui" "$pkgdir/usr/bin/headset-tui"
    install -Dm755 "install-waybar-config.sh" "$pkgdir/usr/share/headset-tui/install-waybar-config.sh"
    install -Dm644 "headset-tui.desktop" "$pkgdir/usr/share/applications/headset-tui.desktop"
    install -Dm644 "assets/icon.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/headset-tui.png"
    install -Dm644 "assets/icon.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/headset-tui.svg"
}
