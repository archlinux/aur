# Maintainer: Avenge Media <avengemediallc at gmail dot com>
# Contributor: Marlon Kranz <dev@marlonkranz.com>
pkgname=dux-music-bin
pkgver=0.1.1
pkgrel=2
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
sha256sums_x86_64=('dec93048cc8babb693671d1c37c3add6e02c0043c76f56667c8ac81c212598d0')
sha256sums_aarch64=('6fc657216e384783ce62a6b57efef50c110792c3f4e4a9ecdd0cf46572348fbc')

package() {
  cp -r --no-preserve=ownership "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/dux-music" "$pkgdir/usr/share/licenses/$pkgname"

  local bin="$pkgdir/usr/bin/dmusic"
  "$bin" completion bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/dmusic"
  "$bin" completion zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_dmusic"
  "$bin" completion fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/dmusic.fish"
}
