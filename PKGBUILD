# Maintainer: Nix24 <nix24nya@gmail.com>

pkgname=hyperclix-bin
pkgver=1.1.1
pkgrel=1
pkgdesc='Unofficial Linux cross-device interconnect client compatible with Xiaomi HyperConnect (prebuilt binary)'
arch=('x86_64')
url='https://github.com/ZeroFormStudio/HyperClix'
license=('MIT')
keywords=('hyperconnect' 'xiaomi' 'screen-mirroring' 'clipboard-sync' 'cross-device' 'wayland' 'x11')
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
conflicts=('hyperclix')
install=hyperclix-bin.install
options=('!debug' '!strip')
_repo='https://github.com/Nixie24/hyperclix-aur'
source=("hyperclix-bin-$pkgver-$pkgrel-$CARCH.tar.zst::$_repo/releases/download/v$pkgver-$pkgrel/hyperclix-bin-$pkgver-$pkgrel-$CARCH.tar.zst")
sha256sums=('0ec3b839ae9ae80b193c7e7b1790f5a1cf7e609f3cb0e963ff3b79a53ab9694b')

package() {
    # The tarball is the installed tree of the source package, so unpacking it
    # reproduces every file and path adjustment made there.
    cp -a "$srcdir/hyperclix-bin-$pkgver-$pkgrel-$CARCH/." "$pkgdir/"
}
