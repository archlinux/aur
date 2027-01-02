# Maintainer: Renarin Kholin <renarinkholin4 at proton dot me>

pkgname=whatup-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Unofficial native client for WhatsApp, with voice and video calls"
arch=(x86_64)
url="https://github.com/renarin-kholin/whatup"
license=(MIT)
# Loaded while running, which namcap does not see: fontconfig, wayland and
# vulkan-icd-loader.
depends=(
    alsa-lib
    fontconfig
    glibc
    hicolor-icon-theme
    libgcc
    libpipewire
    libstdc++
    libxcb
    libxkbcommon
    libxkbcommon-x11
    vulkan-icd-loader
    wayland
)
optdepends=(
    'ffmpeg: previews for the videos you send'
    'ttf-apple-emoji: emoji as on an iPhone'
    'xdg-desktop-portal: choosing files to send, sharing the screen'
)
provides=(whatup)
conflicts=(whatup)
# It is stripped already, which leaves nothing for a debug package.
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/whatup-$pkgver-linux-$CARCH.tar.gz")
sha256sums=('0d58d99d335e8a165320509a4b81320a9d93a67772ec1eb602ff3063e7e92db4')

package() {
    cd "whatup-$pkgver-linux-$CARCH"
    install -Dm755 bin/whatup -t "$pkgdir/usr/bin"
    install -Dm644 share/applications/*.desktop -t "$pkgdir/usr/share/applications"
    install -Dm644 share/metainfo/*.xml -t "$pkgdir/usr/share/metainfo"
    install -d "$pkgdir/usr/share"
    cp -dr --no-preserve=ownership share/icons "$pkgdir/usr/share"
    install -Dm644 share/licenses/whatup/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
