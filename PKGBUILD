# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# Built from a release's source. The release workflow (.github/workflows/release.yml) fills in
# pkgver and the checksum for each tag; beam-tv-bin is the same package, prebuilt.
pkgname=beam-tv
pkgver=0.10.1
pkgrel=1
pkgdesc="Beam: control LG, Samsung, Android/Google, Chromecast and DLNA TVs, Sonos, casting and a wireless 4K second screen from Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/eyadsibai/beam-tv"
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
  'soco-cli: beam sonos commands beyond volume, mute and playback'
)
makedepends=('go')
# Native fixtures use these; the installed program does not.
checkdepends=('jq' 'iproute2' 'openssl' 'dbus' 'git' 'nodejs' 'fish' 'zsh' 'procps-ng')
conflicts=('beam-tv-git' 'beam-tv-bin')
install=beam-tv.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('fe9b2c2a4bf94d37d72c89f05dad876aa1713dd1655faf6450da479537cea895')

build() {
  cd "$pkgname-$pkgver/core"
  # Arch's Go packaging guidelines: the system's flags, a PIE, no network
  export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -ldflags="-linkmode=external -X github.com/eyadsibai/beam-tv/core/internal/version.release=v$pkgver" -o beam ./cmd/beam
}

check() {
  # Run the native Go suite on the source-package builder with discovery disabled.
  # The fixtures themselves enforce their platform and private-network requirements.
  cd "$pkgname-$pkgver/core"
  BEAM_NO_DISCOVERY=1 go test ./...
}

package() {
  cd "$pkgname-$pkgver"
  bash packaging/aur/install-files.sh "$pkgdir" core/beam "$pkgname"
}
