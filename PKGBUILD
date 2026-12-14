# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# A release, prebuilt: the scripts from its source and the Go core (beam-core) that the
# release workflow built and attached. That workflow fills in pkgver and the checksums for
# each tag. Nothing is compiled or tested on install; CI tested this tag.
pkgname=beam-tv-bin
_pkgname=beam-tv
pkgver=0.8.0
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
  'libcec: control the TV this computer is plugged into, over HDMI-CEC'
  "mpv: watch the LG TV's screen (beam tv peek)"
  "openssh: read LG Developer Mode's token (beam devmode fetch)"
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
sha256sums=('5acdebca5858750269b27d24ddf552f2e067fb7eb5646c676b78865c76f1fbba')
sha256sums_x86_64=('81009df25d4d9e6801251ac54de6f250336d466011b1899e936be5fcd3a57703')
sha256sums_aarch64=('5dcec06345b45e0384cf71fe1cdb31a6f67a44b76480ca849d7f997a05b6b39c')

package() {
  cd "$_pkgname-$pkgver"
  bash packaging/aur/install-files.sh "$pkgdir" "$srcdir/beam-core-$pkgver-$CARCH" "$pkgname"
}
