# Maintainer: Avenge Media <avengemediallc at gmail dot com>
# Contributor: Marlon Kranz <dev@marlonkranz.com>
pkgname=dux-music
pkgver=0.1.1
pkgrel=2
pkgdesc="Music player for local libraries, YouTube Music and Navidrome, Subsonic and Jellyfin servers, in the style of Dux Shell"
arch=('x86_64' 'aarch64')
url="https://github.com/duxlabs-dev/dux-music"
# MIT itself; the rest covers the Go modules, TagLib and the fonts built into the binary
license=('MIT' 'Apache-2.0' 'BSD-3-Clause' 'LGPL-2.1-only' 'OFL-1.1' 'Unlicense')
depends=('glibc' 'hicolor-icon-theme' 'libdux-qt-runtime.so' 'qt6-declarative')
makedepends=('go>=2:1.27.5')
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
conflicts=('dux-player' 'dmusic' 'dux-music-bin' 'dux-music-git')
# the binary is linked with -s -w, so there are no symbols for a debug package
options=('!debug')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('3c37beb249a141c0060aef5be0a121a526f4b540d454449c1999400190e19cf0')

_goflags() {
  export GOPATH="$srcdir/gopath" GOPROXY=off
  # -buildvcs=false: the tarball has no .git, and Go would otherwise stamp the AUR checkout around it
  export GOFLAGS="-buildmode=pie -trimpath -mod=vendor -modcacherw -buildvcs=false"
}

build() {
  cd "$pkgname-$pkgver"
  _goflags
  make build QTRUNTIME=0 BUILD_TIME="$(date -u -d "@$SOURCE_DATE_EPOCH" '+%Y-%m-%d_%H:%M:%S')"
}

# No check(): the Go tests take about ten minutes.

package() {
  cd "$pkgname-$pkgver"
  _goflags
  make install QTRUNTIME=0 DESTDIR="$pkgdir" PREFIX=/usr LICENSE_DIR="/usr/share/licenses/$pkgname"

  local bin="$pkgdir/usr/bin/dmusic"
  "$bin" completion bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/dmusic"
  "$bin" completion zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_dmusic"
  "$bin" completion fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/dmusic.fish"
}
