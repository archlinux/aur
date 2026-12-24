# Maintainer: xxanqw <70416831+xxanqw@users.noreply.github.com>
pkgname=spotvoreny-bin
pkgver=0.1.5
pkgrel=1
pkgdesc='Ukrainian desktop client for Spotify with Soloist and librespot'
arch=('x86_64')
url='https://github.com/xxanqw/spotvoreny'
license=('LicenseRef-All-Rights-Reserved' 'Apache-2.0' 'OFL-1.1')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon-x11' 'fontconfig' 'wayland'
         'vulkan-icd-loader' 'xdg-utils' 'ca-certificates' 'wl-clipboard')
optdepends=('noto-fonts-emoji: emoji in artist biographies'
            'ffmpeg: Spotify Canvas video loops in Now Playing'
            'pipewire-audio: live Soloist visualizer in the player bar')
provides=("spotvoreny=$pkgver")
conflicts=('spotvoreny')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/spotvoreny-$pkgver-x86_64.tar.gz")
sha256sums=('b600c8edce793fa43ade0edc4c2e380ffb4d346f61e0502c83eecd950f4a21bb')

package() {
    cp -r "spotvoreny-$pkgver-x86_64/usr" "$pkgdir/"
}
