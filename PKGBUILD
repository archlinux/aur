# Maintainer: Avenge Media <avengemediallc at gmail dot com>
# Contributor: Marlon Kranz <dev@marlonkranz.com>
pkgname=dux-music-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Music player for local libraries, YouTube Music and Navidrome, Subsonic and Jellyfin servers, in the style of Dux Shell (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/duxlabs-dev/dux-music"
# MIT itself; the rest covers the Go modules, TagLib and the fonts built into the binary
license=('MIT' 'Apache-2.0' 'BSD-3-Clause' 'LGPL-2.1-only' 'OFL-1.1' 'Unlicense')
depends=('glibc' 'hicolor-icon-theme' 'libdux-qt-runtime.so' 'qt6-declarative')
optdepends=('mpv: more formats, crossfade, speed, equalizer, several outputs'
            'ffmpeg: loudness measurement and lyrics timing'
            'yt-dlp: YouTube Music tracks that will not stream directly'
            'deno: lets yt-dlp read the YouTube player'
            'pipewire-audio: several outputs and equalizer'
            'wireplumber: system volume and several outputs'
            'pipewire-pulse: sound without mpv'
            'org.freedesktop.secrets: saving server passwords and sign-ins'
            'cast-helper: casting to Chromecast, DLNA and Sonos devices'
            'qt6-imageformats: WebP covers and artist pictures'
            'noto-fonts-cjk: Chinese, Japanese and Korean titles'
            'xdg-utils: opening folders')
provides=("dux-music=$pkgver")
conflicts=('dux-music' 'dux-player' 'dmusic' 'dux-music-git')
options=('!strip' '!debug')
_release="$url/releases/download/v$pkgver"
source_x86_64=("$_release/dmusic-$pkgver-x86_64.tar.gz")
source_aarch64=("$_release/dmusic-$pkgver-aarch64.tar.gz")
sha256sums_x86_64=('35c8bea6bb2b40b062f9cee348e6e5cd2768143aefc54f0620592f3dfe766e1b')
sha256sums_aarch64=('2520b000a56538e8e0d16702f5c24f23888f979d89458d4fcb0b37ed2d45254f')

package() {
  cp -r --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/dux-music" "$pkgdir/usr/share/licenses/$pkgname"

  local bin="$pkgdir/usr/bin/dmusic"
  "$bin" completion bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/dmusic"
  "$bin" completion zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_dmusic"
  "$bin" completion fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/dmusic.fish"
}
