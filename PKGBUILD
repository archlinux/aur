# Maintainer: Alejopek <134131436+Alejopek@users.noreply.github.com>
pkgname=aesy-bin
pkgver=0.1.1
pkgrel=1
pkgdesc="Your phone and your PC, connected: notifications, files, clipboard, music and a touchpad over your own network"
arch=('x86_64')
url="https://github.com/Alejopek/Aesy"
license=('GPL-3.0-or-later AND OFL-1.1 AND (MIT OR Apache-2.0)')
depends=('glibc' 'libgcc' 'openssl' 'wayland' 'libxkbcommon' 'libxcb' 'harfbuzz' 'fontconfig' 'freetype2' 'hicolor-icon-theme')
optdepends=('vulkan-driver: hardware rendering'
            'xdg-desktop-portal: choose files and open links'
            'xdg-user-dirs: find the Downloads folder in any language'
            'scrcpy: see the phone screen and cameras'
            'android-tools: see the phone screen and cameras'
            'curl: check for updates'
            'noto-fonts-emoji: emoji in notifications'
            'tailscale: reach the phone away from home')
provides=("aesy=$pkgver")
conflicts=('aesy')
options=('!strip' '!debug')
install=aesy-bin.install
source=("$url/releases/download/v$pkgver/aesy-$pkgver-linux-$CARCH.tar.gz")
sha256sums=('1e2ecb70c1dcdbaf395f791a4554db87a8b325fac4a3a3d52f7cfa6694d5eb7b')

package() {
    cp -a --no-preserve=ownership "aesy-$pkgver-linux-$CARCH/usr" "$pkgdir/"
    mv "$pkgdir/usr/share/licenses/aesy" "$pkgdir/usr/share/licenses/$pkgname"
}
