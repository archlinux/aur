# Maintainer: xxanqw <70416831+xxanqw@users.noreply.github.com>
pkgname=spotvoreny-bin
pkgver=0.1.10
pkgrel=1
pkgdesc='Unofficial Spotify desktop client with Soloist and librespot'
arch=('x86_64')
url='https://github.com/xxanqw/spotvoreny'
license=('GPL-3.0-only' 'Apache-2.0' 'OFL-1.1' 'Unicode-3.0')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon-x11' 'fontconfig' 'wayland'
         'vulkan-icd-loader' 'xdg-utils' 'ca-certificates' 'wl-clipboard'
         'gst-plugins-base-libs' 'gst-plugins-base' 'gst-plugins-good' 'gst-libav')
optdepends=('noto-fonts-emoji: emoji in artist biographies'
            'noto-fonts: language and script coverage'
            'noto-fonts-cjk: Chinese, Japanese and Korean text'
            'playerctl: control Spotvoreny with MPRIS media keys'
            'pipewire-audio: live Soloist visualizer in the player bar')
provides=("spotvoreny=$pkgver")
conflicts=('spotvoreny')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/spotvoreny-$pkgver-x86_64.tar.gz")
sha256sums=('4a61c2cf2aa5df2ce67f4fb8d9fc8166394866face3dbbcc779ba3469447461c')

package() {
    cp -r "spotvoreny-$pkgver-x86_64/usr" "$pkgdir/"
}
