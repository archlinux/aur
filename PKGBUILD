# Maintainer: Henrik Bernhardt <57109108+Henriklmao@users.noreply.github.com>
pkgname=headset-tui-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Waybar integration for HeadsetControl with an interactive TUI (pre-built binary)'
arch=('x86_64')
url='https://github.com/Henriklmao/headset-tui'
license=('GPL3')
depends=('headsetcontrol')
provides=('headset-tui')
conflicts=('headset-tui' 'headset-tui-git')
source=("$pkgname-$pkgver::https://github.com/Henriklmao/headset-tui/releases/download/v1.0.0/headset-tui-v1.0.0-x86_64-linux-gnu")
sha256sums=('SKIP')

package() {
    install -Dm755 "$srcdir/$pkgname-$pkgver" "$pkgdir/usr/bin/headset-tui"
}
