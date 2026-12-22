# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# A release, prebuilt: the support files from its source and the Go program (beam) that the
# release workflow built and attached. That workflow fills in pkgver and the checksums for
# each tag. Nothing is compiled or tested on install; CI tested this tag.
pkgname=beam-tv-bin
_pkgname=beam-tv
pkgver=0.11.0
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
sha256sums=('a6cd08a8bf4e76e67c2cf9cb2889d122229b63f0ac8c8b3a8d18a58536519159')
sha256sums_x86_64=('28169995c12b7af29818a735d3852d666579759b6e418bedf6ba9faa55219ec8')
sha256sums_aarch64=('1e0c278532b8f6ffe8fd626218d477316cf3b3538806f8aae7e583250bccd0ab')

package() {
  cd "$_pkgname-$pkgver"
  bash packaging/aur/install-files.sh "$pkgdir" "$srcdir/beam-$pkgver-$CARCH" "$pkgname"
}
