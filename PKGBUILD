# Maintainer: steven (yakuda) <yakuda@outlook.de>
pkgname=yakuda-connect-bin
pkgver=2.0.2
pkgrel=1
pkgdesc="Manage WiVRn, VR games and controller bindings on Linux (Rust, ready-made program)"
arch=('x86_64')
url="https://github.com/yakuda-stack/yakuda-connect"
license=('GPL-3.0-or-later')
depends=('glibc' 'gcc-libs' 'fontconfig' 'freetype2' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libglvnd' 'curl' 'hicolor-icon-theme')
options=('!strip' '!debug')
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
provides=("yakuda-connect=$pkgver")
conflicts=('yakuda-connect' 'yakuda-connect-git')
_image="yakuda-connect-${pkgver/_/-}-x86_64.AppImage"
source=("$url/releases/download/v${pkgver/_/-}/$_image")
sha256sums=('f3ae996fabff9786b803ddc83a984c4d4a79a02efd734a7de232b385e533131b')

prepare() {
    chmod +x "$_image"
    rm -rf squashfs-root
    "./$_image" --appimage-extract >/dev/null
}

check() {
    [ "$(squashfs-root/usr/bin/yakuda-connect --version)" = "yakuda-connect ${pkgver/_/-}" ]
}

package() {
    cd squashfs-root/usr
    install -Dm755 bin/yakuda-connect "$pkgdir/usr/bin/yakuda-connect"
    sh share/yakuda-connect/commands.sh "$pkgdir/usr/bin" /usr/bin/yakuda-connect
    install -Dm644 share/applications/yakuda-connect.desktop "$pkgdir/usr/share/applications/yakuda-connect.desktop"
    install -Dm644 share/icons/hicolor/512x512/apps/yakuda-connect.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/yakuda-connect.png"
    install -Dm644 share/icons/hicolor/scalable/apps/yakuda-connect.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/yakuda-connect.svg"
    install -Dm644 share/doc/yakuda-connect/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 -t "$pkgdir/usr/share/doc/yakuda-connect" share/doc/yakuda-connect/README.md share/doc/yakuda-connect/CHANGELOG.md
}
