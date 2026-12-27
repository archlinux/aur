# Maintainer: xxanqw <70416831+xxanqw@users.noreply.github.com>
pkgname=spotvoreny-bin
pkgver=0.1.8
pkgrel=1
pkgdesc='Unofficial Spotify desktop client with Soloist and librespot'
arch=('x86_64')
url='https://github.com/xxanqw/spotvoreny'
license=('GPL-3.0-only' 'Apache-2.0' 'OFL-1.1' 'Unicode-3.0')
depends=('glibc' 'libgcc' 'libxcb' 'libxkbcommon-x11' 'fontconfig' 'wayland'
         'vulkan-icd-loader' 'xdg-utils' 'ca-certificates' 'wl-clipboard')
optdepends=('noto-fonts-emoji: emoji in artist biographies'
            'noto-fonts: language and script coverage'
            'noto-fonts-cjk: Chinese, Japanese and Korean text'
            'ffmpeg: Spotify Canvas video loops in Now Playing'
            'pipewire-audio: live Soloist visualizer in the player bar')
provides=("spotvoreny=$pkgver")
conflicts=('spotvoreny')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/spotvoreny-$pkgver-x86_64.tar.gz")
sha256sums=('c0d503f773198680b3cca75c76002ac79312c41adc7179d4cb3d12f5f139e2f4')

package() {
    cp -r "spotvoreny-$pkgver-x86_64/usr" "$pkgdir/"
}
