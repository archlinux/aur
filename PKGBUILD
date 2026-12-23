# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# rimokon under its name from before the rename, for those who installed it by that name: the
# rest of this file is the same as rimokon's. It can't be an empty package that depends on
# rimokon: pacman would have to ask whether to remove this one, and an update that asks
# nothing (yay --noconfirm, as Omarchy's) would fail.
# Built from a release's source. The release workflow (.github/workflows/release.yml) fills in
# pkgver and the checksum for each tag; rimokon-bin is the same package, prebuilt.
pkgname=beam-tv
pkgver=0.13.0
pkgrel=1
pkgdesc="Rimokon under its old name, Beam: the same program as rimokon, updated with it"
arch=('x86_64' 'aarch64')
url="https://github.com/eyadsibai/rimokon"
license=('MIT')
depends=('ffmpeg')
optdepends=(
  'yt-dlp: list YouTube search results and cast web links requiring extraction'
  'iproute2: fallback neighbour MAC lookup for Wake-on-LAN and discovery'
  'avahi: find LG TVs automatically (LGwebOSTV.local)'
  'sunshine: use the TV as a wireless Hyprland monitor (tv-screen)'
  'hyprland: wireless monitor (tv-screen)'
  'ufw: beam firewall'
  'libcec: control the TV this computer is plugged into, over HDMI-CEC'
  "mpv: watch the LG TV's screen (beam tv peek)"
  "openssh: read LG Developer Mode's token (beam devmode fetch)"
  'qrencode: a QR code for the phone remote (beam web)'
  'soco-cli: extended beam sonos commands'
  'quickshell: the remote and caster windows (rimokon remote --window, rimokon cast --window)'
  'ttf-jetbrains-mono-nerd: icon glyphs in the standalone remote and caster windows'
)
makedepends=('go')
conflicts=('beam-tv-bin' 'beam-tv-git' 'rimokon' 'rimokon-bin')
options=('!debug')   # two names' -debug packages would have the same file
install=beam-tv.install
source=("rimokon-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('d18e32865943857827d9fb3032f66998f6a122a575e92c65b38f5424388b4ba4')

# The archived repo name changes when the owner renames it. During the
# bridge accept either exact archive root, never an unrelated directory.
_source_root() {
  if [[ -d "$srcdir/rimokon-$pkgver" ]]; then
    cd "$srcdir/rimokon-$pkgver"
  else
    cd "$srcdir/beam-tv-$pkgver"
  fi
}

build() {
  _source_root
  cd core
  # Arch's Go packaging guidelines: the system's flags, a PIE, no network
  export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=vendor -modcacherw"
  go build -ldflags="-linkmode=external -X github.com/eyadsibai/beam-tv/core/internal/version.release=v$pkgver" -o rimokon ./cmd/beam
}

check() {
  # The full native suite runs in CI, including an Arch container. A local
  # source-package build only checks the executable and fast unit packages.
  (
    set -e
    _source_root
    cd core
    # Reuse the build's Go cache, but never the builder's Rimokon settings.
    export GOCACHE="${GOCACHE:-${XDG_CACHE_HOME:-$HOME/.cache}/go-build}"
    scratch=$(mktemp -d "$srcdir/.rimokon-check.XXXXXX")
    trap 'rm -rf "$scratch"' EXIT
    export HOME="$scratch" XDG_CONFIG_HOME="$scratch/config" XDG_STATE_HOME="$scratch/state" XDG_CACHE_HOME="$scratch/cache" BEAM_NO_DISCOVERY=1
    actual=$(./rimokon version)
    printf '%s\n' "$actual"
    [[ ${actual##* } == "v$pkgver" ]]
    [[ ! -e "$XDG_CONFIG_HOME/rimokon" && ! -L "$XDG_CONFIG_HOME/rimokon" ]]
    go test ./internal/version ./internal/shared/apps ./internal/shared/config
  )
}

package() {
  _source_root
  bash packaging/aur/install-files.sh "$pkgdir" core/rimokon "$pkgname"
}
