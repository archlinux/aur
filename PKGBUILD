# Maintainer: steven (yakuda) <yakuda@outlook.de>
pkgname=yakuda-connect
pkgver=2.0.3
pkgrel=1
pkgdesc="Manage WiVRn, VR games and controller bindings on Linux (Rust)"
arch=('x86_64')
url="https://github.com/yakuda-stack/yakuda-connect"
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libglvnd' 'curl' 'hicolor-icon-theme')
makedepends=('cargo')
options=('!lto' '!debug')
optdepends=('wivrn-server: VR streaming server (core function)'
            'wivrn-dashboard: settings window of WiVRn'
            'xrizer: OpenVR games on WiVRn'
            'opencomposite-git: OpenVR games on WiVRn (alternative)'
            'openxr: turning with the stick'
            'android-tools: install the WiVRn app on the headset and connect over USB'
            'libpulse: switch microphone and sound (pactl)'
            'polkit: firewall, network buffers and real-time permissions (pkexec)'
            'libcap: VR priority (setcap)'
            'iproute2: detect the connected headset (ss)'
            'xdg-utils: open links and folders'
            'flatpak: tools from Flathub'
            'fuse2: older AppImage tools'
            'fuse3: AppImage tools'
            'yay: install tools from the AUR'
            'paru: install tools from the AUR')
provides=('yakuda-connect')
conflicts=('yakuda-connect-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v${pkgver/_/-}.tar.gz")
sha256sums=('60ded46c53f511f66a0f59e31dafa834a8d2a5ca402cca9845b4d4652f80c594')

prepare() {
    cd "$pkgname-${pkgver/_/-}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-${pkgver/_/-}"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target CARGO_INCREMENTAL=0
    echo "Building takes 5 to 30 minutes and needs about 7 GB of free memory."
    echo "Less memory? Use the AppImage: $url/releases/latest"
    cargo build --frozen --release
}

package() {
    cd "$pkgname-${pkgver/_/-}"
    install -Dm755 target/release/yakuda-connect "$pkgdir/usr/bin/yakuda-connect"
    sh packaging/commands.sh "$pkgdir/usr/bin" /usr/bin/yakuda-connect
    install -Dm644 packaging/yakuda-connect.desktop "$pkgdir/usr/share/applications/yakuda-connect.desktop"
    install -Dm644 assets/yakuda-connect.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/yakuda-connect.png"
    install -Dm644 assets/yakuda-connect.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/yakuda-connect.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/yakuda-connect/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/yakuda-connect/README.md"
    install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/yakuda-connect/CHANGELOG.md"
}
