# Maintainer: Nix24 <nix24nya@gmail.com>

pkgname=hyperclix
pkgver=2.3.0
pkgrel=1
pkgdesc='Unofficial Linux cross-device interconnect client compatible with Xiaomi HyperConnect'
arch=('x86_64')
url='https://github.com/ZeroFormStudio/HyperClix'
license=('MIT')
depends=(
    'ffmpeg'
    'glibc'
    'hicolor-icon-theme'
    'libpipewire'
    'libxcb'
    'libxkbcommon'
    'libxkbcommon-x11'
)
makedepends=(
    'clang'
    'fontconfig'
    'freetype2'
    'libva'
    'pkgconf'
    'protobuf'
    'rust'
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
install=hyperclix.install
# rustls pulls ring, whose assembly/LTO objects are incompatible with
# makepkg's -flto=auto in CFLAGS/LDFLAGS.
options=('!debug' '!lto')
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
    'ufw-hyperclix'
)
sha256sums=('838d07aa0c95b7162804473512637b3b770b938f379229990e00f2d41f964306'
    '61551fc68df1bf8da705cd7d379ff577ed00017a6a326db261e212d9a8f67c7a')

build() {
    cd "HyperClix-$pkgver" || exit 1
    cargo build --release --workspace --bins --locked
}

package() {
    cd "HyperClix-$pkgver" || exit 1

    install -Dm755 target/release/hyperclix-app "$pkgdir/usr/bin/hyperclix"
    # Arch FHS: keep the unprivileged helper out of /usr/libexec.
    install -Dm755 target/release/hyperclix-p2pd "$pkgdir/usr/lib/hyperclix/hyperclix-p2pd"

    install -Dm644 packaging/p2pd/hyperclix-p2pd.service \
        "$pkgdir/usr/lib/systemd/system/hyperclix-p2pd.service"
    install -Dm644 packaging/p2pd/xyz.zeroform.HyperClix.P2P.service \
        "$pkgdir/usr/share/dbus-1/system-services/xyz.zeroform.HyperClix.P2P.service"
    sed -i 's|/usr/libexec/hyperclix-p2pd|/usr/lib/hyperclix/hyperclix-p2pd|g' \
        "$pkgdir/usr/lib/systemd/system/hyperclix-p2pd.service" \
        "$pkgdir/usr/share/dbus-1/system-services/xyz.zeroform.HyperClix.P2P.service"

    install -Dm644 packaging/p2pd/hyperclix-p2p.sysusers.conf \
        "$pkgdir/usr/lib/sysusers.d/hyperclix-p2p.conf"
    install -Dm644 packaging/p2pd/90-hyperclix-unmanaged.conf \
        "$pkgdir/usr/lib/NetworkManager/conf.d/90-hyperclix-unmanaged.conf"
    install -Dm644 packaging/p2pd/xyz.zeroform.HyperClix.P2P.conf \
        "$pkgdir/usr/share/dbus-1/system.d/xyz.zeroform.HyperClix.P2P.conf"
    install -Dm644 packaging/p2pd/xyz.zeroform.hyperclix.policy \
        "$pkgdir/usr/share/polkit-1/actions/xyz.zeroform.hyperclix.policy"
    install -Dm644 packaging/p2pd/50-xyz.zeroform.hyperclix.rules \
        "$pkgdir/usr/share/polkit-1/rules.d/50-xyz.zeroform.hyperclix.rules"

    install -Dm644 packaging/io.hyperclix.App.desktop \
        "$pkgdir/usr/share/applications/io.hyperclix.App.desktop"
    install -Dm644 crates/hyperclix-app/assets/icons/32x32.png \
        "$pkgdir/usr/share/icons/hicolor/32x32/apps/io.hyperclix.App.png"
    install -Dm644 crates/hyperclix-app/assets/icons/128x128.png \
        "$pkgdir/usr/share/icons/hicolor/128x128/apps/io.hyperclix.App.png"
    install -Dm644 crates/hyperclix-app/assets/icons/icon.png \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/io.hyperclix.App.png"
    install -Dm644 crates/hyperclix-app/assets/icons/icon.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.hyperclix.App.svg"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # ufw application profile for the phone-initiated RTP/RTCP media stream.
    install -Dm644 "$srcdir/ufw-hyperclix" "$pkgdir/etc/ufw/applications.d/hyperclix"
}
