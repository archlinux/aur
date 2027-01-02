# Maintainer: Renarin Kholin <renarinkholin4 at proton dot me>

pkgname=whatup-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Unofficial native client for WhatsApp, with voice and video calls"
arch=(x86_64)
url="https://github.com/renarin-kholin/whatup"
license=(MIT OFL-1.1)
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
    'xdg-desktop-portal: choosing files to send, sharing the screen'
)
provides=(whatup)
conflicts=(whatup)
# It is stripped already, which leaves nothing for a debug package.
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/whatup-$pkgver-linux-$CARCH.tar.gz")
sha256sums=('21bc0a4c0a5969abc7d041f9e854e505f49a55274a3be217f2d3490e1144612f')

package() {
    cd "whatup-$pkgver-linux-$CARCH"
    install -Dm755 bin/whatup -t "$pkgdir/usr/bin"
    install -Dm644 share/applications/*.desktop -t "$pkgdir/usr/share/applications"
    install -Dm644 share/metainfo/*.xml -t "$pkgdir/usr/share/metainfo"
    install -d "$pkgdir/usr/share"
    cp -dr --no-preserve=ownership share/icons "$pkgdir/usr/share"
    install -Dm644 share/licenses/whatup/* -t "$pkgdir/usr/share/licenses/$pkgname"
}
