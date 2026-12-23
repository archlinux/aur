# Maintainer: Eyad Sibai <eyadsibai at users dot noreply dot github dot com>
# rimokon-bin under its name from before the rename, for those who installed it by that name: the
# rest of this file is the same as rimokon-bin's. It can't be an empty package that depends on
# rimokon-bin: pacman would have to ask whether to remove this one, and an update that asks
# nothing (yay --noconfirm, as Omarchy's) would fail.
# A release, prebuilt: the support files from its source and the Go program that the
# release workflow built and attached. That workflow fills in pkgver and the checksums for
# each tag. Nothing is compiled or tested on install; CI tested this tag.
pkgname=beam-tv-bin
_pkgname=rimokon
pkgver=0.13.0
pkgrel=1
pkgdesc="Rimokon under its old name, Beam: the same program as rimokon-bin, updated with it"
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
provides=("beam-tv=$pkgver")
conflicts=('beam-tv' 'beam-tv-git' 'rimokon' 'rimokon-bin')
options=('!debug' '!strip')   # keep the exact verified release bytes
install=beam-tv.install
source=("$_pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("rimokon-$pkgver-x86_64::$url/releases/download/v$pkgver/rimokon-linux-amd64")
source_aarch64=("rimokon-$pkgver-aarch64::$url/releases/download/v$pkgver/rimokon-linux-arm64")
sha256sums=('d18e32865943857827d9fb3032f66998f6a122a575e92c65b38f5424388b4ba4')
sha256sums_x86_64=('4ec88a41abb878087c893e9d7dfec1efa6f131480b663e22585bf5df91d101f5')
sha256sums_aarch64=('692e1d9dccf0146df17bf773e11043f2691a6aebe13b83c76d72662ca7e19acf')

# The archived repo name changes when the owner renames it. During the
# bridge accept either exact archive root, never an unrelated directory.
_source_root() {
  if [[ -d "$srcdir/rimokon-$pkgver" ]]; then
    cd "$srcdir/rimokon-$pkgver"
  else
    cd "$srcdir/beam-tv-$pkgver"
  fi
}

package() {
  _source_root
  bash packaging/aur/install-files.sh "$pkgdir" "$srcdir/rimokon-$pkgver-$CARCH" "$pkgname"
}
