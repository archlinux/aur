# Maintainer: Nix24 <nix24nya@gmail.com>

pkgname=hyperclix-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Unofficial Linux cross-device interconnect client compatible with Xiaomi HyperConnect (prebuilt binary)'
arch=('x86_64')
url='https://github.com/ZeroFormStudio/HyperClix'
license=('MIT')
# Compiled against Arch's own FFmpeg/OpenSSL by the packaging CI, so the
# dependency set matches the source package.
depends=(
  'alsa-lib'
  'dbus'
  'ffmpeg'
  'gtk3'
  'hicolor-icon-theme'
  'iw'
  'libpipewire'
  'librsvg'
  'openssl'
  'polkit'
  'wayland'
  'webkit2gtk-4.1'
  'wpa_supplicant'
)
optdepends=(
  'bluez: Pairing-free Bluetooth LE device discovery'
  'libva: VA-API hardware video decoding'
  'networkmanager: Automatic unmanaged-interface rules for Wi-Fi Direct'
  'pipewire: Virtual webcam output from phone camera'
  'ufw: Firewall profile for inbound screen-mirroring media'
  'xdg-desktop-portal: Native desktop file picker dialogs'
)
provides=('hyperclix')
conflicts=('hyperclix' 'hyperclix-git')
install=hyperclix-bin.install
options=('!debug' '!strip')
_repo='https://github.com/Nixie24/hyperclix-aur'
source=("hyperclix-bin-$pkgver-$pkgrel-$CARCH.tar.zst::$_repo/releases/download/v$pkgver-$pkgrel/hyperclix-bin-$pkgver-$pkgrel-$CARCH.tar.zst")
sha256sums=(
  'e250958ce3ef085533d225b7af566cf78afc3cc59583a50cdb72b2b5f6b1c437'
)

package() {
  # The tarball is the installed tree of the source package, so unpacking it
  # reproduces every file and path adjustment made there.
  cp -a "$srcdir/hyperclix-bin-$pkgver-$pkgrel-$CARCH/." "$pkgdir/"
}