# Maintainer: Nix24 <nix24nya@gmail.com>

pkgname=hyperclix-bin
pkgver=2.3.0
pkgrel=1
pkgdesc='Unofficial Linux cross-device interconnect client compatible with Xiaomi HyperConnect (prebuilt binary)'
arch=('x86_64')
url='https://github.com/ZeroFormStudio/HyperClix'
license=('MIT')
# The tarball is built from the source package in this repository's CI, so the
# runtime dependency set matches the source package.
depends=(
    'ffmpeg'
    'glibc'
    'hicolor-icon-theme'
    'libpipewire'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
)
optdepends=(
    'bluez: Pairing-free Bluetooth LE device discovery'
    'intel-media-driver: VA-API hardware video decoding for newer Intel GPUs'
    'iw: Concurrent Wi-Fi Direct capability probing'
    'libva-intel-driver: VA-API hardware video decoding for older Intel GPUs'
    'mesa: VA-API hardware video decoding for AMD GPUs'
    'networkmanager: Automatic unmanaged-interface rules for Wi-Fi Direct'
    'pipewire: Audio playback and virtual webcam output'
    'polkit: Desktop authorization for the Wi-Fi Direct helper'
    'ufw: Firewall profile for inbound screen-mirroring media'
    'vulkan-intel: Vulkan rendering backend for Intel GPUs'
    'vulkan-radeon: Vulkan rendering backend for AMD GPUs'
    'wpa_supplicant: Concurrent Wi-Fi Direct peer-to-peer connection'
    'xdg-desktop-portal: Native desktop file picker dialogs'
)
provides=('hyperclix')
conflicts=('hyperclix')
install=hyperclix-bin.install
options=('!debug' '!strip')
_repo='https://github.com/Nixie24/hyperclix-aur'
source=("hyperclix-bin-$pkgver-$pkgrel-$CARCH.tar.zst::$_repo/releases/download/v$pkgver-$pkgrel/hyperclix-bin-$pkgver-$pkgrel-$CARCH.tar.zst")
sha256sums=('532ee45639d98efc0246636951d25dfd304ea6bc8b0254d31e289f20644c1259')

package() {
    # The tarball is the installed tree of the source package, so unpacking it
    # reproduces every file and path adjustment made there.
    cp -a "$srcdir/hyperclix-bin-$pkgver-$pkgrel-$CARCH/." "$pkgdir/"
}
