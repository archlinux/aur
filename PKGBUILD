# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# Built from a release's source. The release workflow (.github/workflows/release.yml) fills in
# pkgver and the checksum for each tag; beam-tv-bin is the same package, prebuilt.
pkgname=beam-tv
pkgver=0.8.0
pkgrel=1
pkgdesc="Beam: control LG, Samsung, Android/Google, Chromecast and DLNA TVs, Sonos, casting and a wireless 4K second screen from Linux"
arch=('x86_64' 'aarch64')
url="https://github.com/eyadsibai/beam-tv"
license=('MIT')
depends=('python' 'uv' 'jq' 'bash' 'ffmpeg' 'yt-dlp' 'iproute2')
optdepends=(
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
conflicts=('beam-tv-git' 'beam-tv-bin')
install=beam-tv.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5acdebca5858750269b27d24ddf552f2e067fb7eb5646c676b78865c76f1fbba')

build() {
  cd "$pkgname-$pkgver/core"
  # Arch's Go packaging guidelines: the system's flags, a PIE, no network
  export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_CXXFLAGS="${CXXFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"
  go build -o beam-core ./cmd/beam-core
}

check() {
  # The Go core's own tests; the whole suite ran in CI on this tag, and parts of it
  # depend on the machine (network namespaces, coreutils), so it isn't repeated here
  cd "$pkgname-$pkgver/core"
  BEAM_NO_DISCOVERY=1 go test ./...
}

package() {
  cd "$pkgname-$pkgver"
  bash packaging/aur/install-files.sh "$pkgdir" core/beam-core "$pkgname"
}
