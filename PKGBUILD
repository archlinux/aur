# Maintainer: Nix24 <nix24nya@gmail.com>

pkgname=hyperclix
pkgver=1.1.0
pkgrel=1
pkgdesc='Unofficial Linux cross-device interconnect client compatible with Xiaomi HyperConnect'
arch=('x86_64')
url='https://github.com/ZeroFormStudio/HyperClix'
license=('MIT')
keywords=('hyperconnect' 'xiaomi' 'screen-mirroring' 'clipboard-sync' 'cross-device' 'wayland' 'x11')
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
makedepends=(
    'cargo'
    'clang'
    'nodejs'
    'pkgconf'
    'pnpm'
    'protobuf'
    'rust'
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
install=hyperclix.install
# Ring ships GCC-incompatible assembly/LTO objects; makepkg's -flto=auto in
# CFLAGS/LDFLAGS makes the final rust-lld link lose ring's symbols.
options=('!debug' '!lto')
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
    'ufw-hyperclix'
)
sha256sums=(
    '5a2fb838364e4987d7a99b23b17956e3f22ab8b7f2ed70cd9652d1f1e96cf911'
    '61551fc68df1bf8da705cd7d379ff577ed00017a6a326db261e212d9a8f67c7a'
)

prepare() {
    cd "HyperClix-$pkgver" || exit 1
    pnpm --dir ui install --frozen-lockfile
}

build() {
    cd "HyperClix-$pkgver" || exit 1

    # Tailwind v4's automatic source detection scans nothing in a source tree
    # without .git (as makepkg extracts it), so it emits no utility classes and
    # the UI renders unstyled. Point the scanner at the UI sources explicitly.
    grep -q '@source "./src"' ui/src/index.css ||
        printf '\n@source "./src";\n' >>ui/src/index.css

    pnpm --dir ui build

    # Upstream pins rust-version 1.100; Arch's stable toolchain may lag behind it.
    cargo build --release --workspace --bins --locked --ignore-rust-version
}

package() {
    cd "HyperClix-$pkgver" || exit 1

    # The repository installer arranges binaries, services and assets on a
    # filesystem root; BIN_DIR points at the freshly built release artifacts.
    DESTDIR="$pkgdir" BIN_DIR="$srcdir/HyperClix-$pkgver/target/release" \
        LICENSE_DIR="/usr/share/licenses/$pkgname" bash packaging/install.sh

    # Arch FHS: keep the unprivileged helper out of /usr/libexec.
    install -Dm755 "$pkgdir/usr/libexec/hyperclix-p2pd" "$pkgdir/usr/lib/hyperclix/hyperclix-p2pd"
    rm -rf -- "${pkgdir:?}/usr/libexec"
    sed -i 's|/usr/libexec/hyperclix-p2pd|/usr/lib/hyperclix/hyperclix-p2pd|g' \
        "$pkgdir/usr/lib/systemd/system/hyperclix-p2pd.service" \
        "$pkgdir/usr/share/dbus-1/system-services/xyz.zeroform.HyperClix.P2P.service"

    # The GTK window reports the Wayland app_id "hyperclix-ui" (derived from the
    # binary name, not Tauri's identifier), so launchers only bind the icon when
    # the desktop entry's file id and StartupWMClass match it. Upstream ships the
    # reverse-DNS identifier on both, which leaves the window iconless.
    mv "$pkgdir/usr/share/applications/xyz.zeroform.HyperClix.desktop" \
        "$pkgdir/usr/share/applications/hyperclix-ui.desktop"
    sed -i 's/^StartupWMClass=.*/StartupWMClass=hyperclix-ui/' \
        "$pkgdir/usr/share/applications/hyperclix-ui.desktop"

    # ufw application profile for the phone-initiated RTP/RTCP media stream.
    install -Dm644 "$srcdir/ufw-hyperclix" "$pkgdir/etc/ufw/applications.d/hyperclix"
}
