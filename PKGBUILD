# Maintainer: Avenge Media <avengemediallc at gmail dot com>
# Contributor: Marlon Kranz <dev@marlonkranz.com>
pkgname=dux-music-git
_pkgname=dux-music
pkgver=0.1.1.r5.g5026847
pkgrel=1
pkgdesc="Music player for local libraries, YouTube Music and Navidrome, Subsonic and Jellyfin servers, in the style of Dux Shell (latest master)"
arch=('x86_64' 'aarch64')
url="https://github.com/duxlabs-dev/dux-music"
# MIT itself; the rest covers the Go modules, TagLib and the fonts built into the binary
license=('MIT' 'Apache-2.0' 'BSD-3-Clause' 'LGPL-2.1-only' 'OFL-1.1' 'Unlicense')
depends=('glibc' 'hicolor-icon-theme' 'libdux-qt-runtime.so' 'qt6-declarative')
makedepends=('go>=2:1.27.5' 'git')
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
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname" 'dmusic' 'dux-music-bin' 'dux-player')
replaces=('dux-player-git')
# the binary is linked with -s -w, so there are no symbols for a debug package
options=('!debug')
source=("$_pkgname::git+$url.git"
        "dux-qml-common::git+https://github.com/duxlabs-dev/dux-qml-common.git")
sha256sums=('SKIP'
            'SKIP')

pkgver() {
  cd "$_pkgname"
  # without a tag: r<count>.<hash>, which sorts below any tagged version
  local desc
  if desc=$(git describe --long --tags 2>/dev/null); then
    sed 's/^v//;s/-\(alpha\|beta\|rc\)/\1/;s/\([^-]*-g\)/r\1/;s/-/./g' <<<"$desc"
  else
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

prepare() {
  cd "$_pkgname"
  git submodule init dux-qml-common
  git config submodule.dux-qml-common.url "$srcdir/dux-qml-common"
  git -c protocol.file.allow=always submodule update dux-qml-common
}

build() {
  cd "$_pkgname"
  export GOPATH="$srcdir/gopath"
  export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
  make build QTRUNTIME=0
}

package() {
  cd "$_pkgname"
  export GOPATH="$srcdir/gopath"
  export GOFLAGS="-mod=readonly -modcacherw"
  make install QTRUNTIME=0 DESTDIR="$pkgdir" PREFIX=/usr LICENSE_DIR="/usr/share/licenses/$pkgname"

  local bin="$pkgdir/usr/bin/dmusic"
  "$bin" completion bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/dmusic"
  "$bin" completion zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_dmusic"
  "$bin" completion fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/dmusic.fish"
}
