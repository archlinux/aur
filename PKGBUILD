pkgname=orangplayer-bin
pkgver=2.1.0
pkgrel=1
pkgdesc="Media player for your files, YouTube, YT Music, SoundCloud and Spotify, with lyrics, downloads and skins"
arch=('x86_64')
url="https://github.com/OrangLT/OrangPlayer"
license=('GPL-3.0-or-later')
# libmpv comes from mpv, so ffmpeg updates cant break the player
depends=('mpv' 'libpulse' 'libglvnd' 'libxkbcommon' 'libxkbcommon-x11' 'libxcursor' 'libxi' 'fontconfig' 'libssl.so=3-64' 'gcc-libs' 'glibc' 'ffmpeg' 'yt-dlp' 'hicolor-icon-theme')
optdepends=('noto-fonts-cjk: Chinese, Japanese and Korean lyrics and titles'
            'discord: Rich Presence')
provides=('orangplayer')
conflicts=('orangplayer' 'orang-player')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/orangplayer-$pkgver-x86_64.tar.zst")
sha256sums=('136566cf6f736952fc17a58c12555f0c2e883a7305e19db189f2c11f707b13d6')

package() {
    cp -a usr "$pkgdir/"
}
