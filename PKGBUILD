# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# A release, prebuilt: the scripts from its source and the Go core (beam-core) that the
# release workflow built and attached. That workflow fills in pkgver and the checksums for
# each tag. Nothing is compiled or tested on install; CI tested this tag.
pkgname=beam-tv-bin
_pkgname=beam-tv
pkgver=0.7.0
pkgrel=1
pkgdesc="Beam: control LG, Samsung, Android/Google, Chromecast and DLNA TVs, Sonos, casting and a wireless 4K second screen from Linux (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/eyadsibai/beam-tv"
license=('MIT')
depends=('python' 'uv' 'jq' 'bash' 'ffmpeg' 'yt-dlp' 'iproute2')
optdepends=(
  'avahi: find LG TVs automatically (LGwebOSTV.local)'
  'sunshine: use the TV as a wireless Hyprland monitor (tv-screen)'
  'hyprland: wireless monitor (tv-screen)'
  'ufw: beam firewall'
  'libcec: control the TV this computer is plugged into, over HDMI-CEC (cectv)'
  "mpv: watch the LG TV's screen (lgtv peek)"
  "openssh: read LG Developer Mode's token (lgtv devmode)"
  'qrencode: a QR code for the phone remote (beam web)'
  'soco-cli: beam sonos commands beyond volume, mute and playback'
)
provides=("$_pkgname=$pkgver")
conflicts=('beam-tv' 'beam-tv-git')
options=('!debug')   # beam-core comes stripped
install=beam-tv.install
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("beam-core-$pkgver-x86_64::$url/releases/download/v$pkgver/beam-core-linux-amd64")
source_aarch64=("beam-core-$pkgver-aarch64::$url/releases/download/v$pkgver/beam-core-linux-arm64")
sha256sums=('8f98e0a4baec8d64aef5231d04210fc9eaa82bffba182199dd594a58d23c4c47')
sha256sums_x86_64=('c6af761b8dc01aac5c751b603fb6ab8fc1b410e17152c3ffe12d455289763bd0')
sha256sums_aarch64=('133cb16a1767d3aaddb902647c5874a54593b62b994d185b8a9c7419bc6528d2')

package() {
  cd "$_pkgname-$pkgver"
  bash packaging/aur/install-files.sh "$pkgdir" "$srcdir/beam-core-$pkgver-$CARCH" "$pkgname"
}
