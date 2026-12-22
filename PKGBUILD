# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# A release, prebuilt: the support files from its source and the Go program (beam) that the
# release workflow built and attached. That workflow fills in pkgver and the checksums for
# each tag. Nothing is compiled or tested on install; CI tested this tag.
pkgname=beam-tv-bin
_pkgname=beam-tv
pkgver=0.12.0
pkgrel=1
pkgdesc="Beam: control LG, Samsung, Android/Google, Chromecast and DLNA TVs, Sonos, casting and a wireless 4K second screen from Linux (prebuilt)"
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
  'soco-cli: extended beam sonos commands'
)
provides=("$_pkgname=$pkgver")
conflicts=('beam-tv' 'beam-tv-git')
options=('!debug')   # beam comes stripped
install=beam-tv.install
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("beam-$pkgver-x86_64::$url/releases/download/v$pkgver/beam-linux-amd64")
source_aarch64=("beam-$pkgver-aarch64::$url/releases/download/v$pkgver/beam-linux-arm64")
sha256sums=('64bfc7afbfd26b64e3e31c592e40dd29854c478e25a644c972cd46d2efd81a55')
sha256sums_x86_64=('19247e0049d5fdc54895a129da51ea13a985df11d6ca9266fc7d2805d3d8b34c')
sha256sums_aarch64=('f3a690ed3c62a234a07e3bb66c67540f37fd0af46e70af6f9f427efeb4de664b')

package() {
  cd "$_pkgname-$pkgver"
  bash packaging/aur/install-files.sh "$pkgdir" "$srcdir/beam-$pkgver-$CARCH" "$pkgname"
}
