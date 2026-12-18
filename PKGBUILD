# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# A release, prebuilt: the support files from its source and the Go program (beam) that the
# release workflow built and attached. That workflow fills in pkgver and the checksums for
# each tag. Nothing is compiled or tested on install; CI tested this tag.
pkgname=beam-tv-bin
_pkgname=beam-tv
pkgver=0.9.0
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
  'soco-cli: beam sonos commands beyond volume, mute and playback'
)
provides=("$_pkgname=$pkgver")
conflicts=('beam-tv' 'beam-tv-git')
options=('!debug')   # beam comes stripped
install=beam-tv.install
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("beam-$pkgver-x86_64::$url/releases/download/v$pkgver/beam-linux-amd64")
source_aarch64=("beam-$pkgver-aarch64::$url/releases/download/v$pkgver/beam-linux-arm64")
sha256sums=('c1ac9afed8c5713bd59457250646c860396310aaca94cff932c968b562616e39')
sha256sums_x86_64=('3dd506c9176c8e7c992261676a7da970ee87977f17c053f96cf809ea65b0d4c0')
sha256sums_aarch64=('e2e24ab42a27b9a00851d10215fe68442753dd602a7ad6de3025afc9c18dbe33')

package() {
  cd "$_pkgname-$pkgver"
  bash packaging/aur/install-files.sh "$pkgdir" "$srcdir/beam-$pkgver-$CARCH" "$pkgname"
}
