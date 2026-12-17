# Maintainer: Marlon Kranz <dev@marlonkranz.com>
pkgname=dux-music-git
_pkgname=dux-music
pkgver=r292.57a616e
pkgrel=1
pkgdesc="Music player for local libraries, YouTube Music and Navidrome, Subsonic and Jellyfin servers, in the style of Dux Shell (latest master)"
arch=('x86_64' 'aarch64')
url="https://github.com/Conava/dux-music"
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'dux-qt-runtime')
makedepends=('go>=2:1.27' 'git')
optdepends=('mpv: ALAC and other formats, crossfade, equalizer, several outputs'
            'ffmpeg: loudness and silence measurement, lyrics timing'
            'wireplumber: several outputs, equalizer, system volume'
            'org.freedesktop.secrets: storing server passwords and sign-in tokens'
            'yt-dlp: YouTube Music tracks YouTube refuses to stream directly'
            'deno: age-restricted YouTube Music tracks, with yt-dlp'
            'cast-helper: casting')
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname" 'dmusic' 'dux-player')
replaces=('dux-player-git')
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
  make install QTRUNTIME=0 DESTDIR="$pkgdir" PREFIX=/usr LICENSE_DIR=/usr/share/licenses/$pkgname
}
