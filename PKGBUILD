# Maintainer: Wabuo <6383080+Wabuo@users.noreply.github.com>
# Contributor: Samuel Bachmann <samuel.bachmann@gmail.com>
pkgname=dropshade-bin
_name=dropshade
pkgver=0.17.0 # x-release-please-version
pkgrel=1
pkgdesc="A modern drop-down terminal, written in Rust and built on iced and alacritty_terminal. Uses layer-shell where available — ships a GNOME Shell extension. Global hotkey, tray icon, GPU (wgpu) or CPU (tiny-skia) rendering."
arch=('x86_64' 'aarch64')
url="https://github.com/samuelba/dropshade"
license=('MIT' 'GPL-2.0-or-later')
depends=('glibc' 'libgcc' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
optdepends=(
    'vulkan-icd-loader: GPU rendering instead of the CPU fallback'
    'gnome-shell: drop down on GNOME through the bundled Shell extension'
    'xdg-desktop-portal: global hotkey on KDE Plasma'
    'libxcursor: X11 sessions'
    'libxi: X11 sessions'
    'libxrandr: X11 sessions'
)
provides=("$_name")
conflicts=("$_name")
options=('!debug' '!strip')
# Upstream release-signing key ("Dropshade repository"). makepkg verifies the
# .sig files natively against validpgpkeys. Import the key once:
#   gpg --keyserver keyserver.ubuntu.com --recv-keys D8EEAF75CF91C1CE7DCD8375D437AC798AE737C2
# (or import packaging/repo/dropshade.asc from the upstream source tree).
validpgpkeys=('D8EEAF75CF91C1CE7DCD8375D437AC798AE737C2')
source_x86_64=("$url/releases/download/v$pkgver/$_name-$pkgver-x86_64-linux.tar.gz"
               "$url/releases/download/v$pkgver/$_name-$pkgver-x86_64-linux.tar.gz.sig")
source_aarch64=("$url/releases/download/v$pkgver/$_name-$pkgver-aarch64-linux.tar.gz"
                "$url/releases/download/v$pkgver/$_name-$pkgver-aarch64-linux.tar.gz.sig")
sha256sums_x86_64=('e3109c102a82a852ce0595f94a85c6cc5b538d88b0220441867a0f1073673856'
                   'SKIP')
sha256sums_aarch64=('a28aea4cfecdb28c8b7dea16d62d7a44c2a3edf9f21464869aa8b3d272a55392'
                    'SKIP')

package() {
    cd "$_name-$pkgver-$CARCH-linux"
    local app_id=dev.samuelba.Dropshade
    local extension="$pkgdir/usr/share/gnome-shell/extensions/dropshade@samuelba.dev"

    install -Dm755 dropshade -t "$pkgdir/usr/bin/"
    install -Dm644 "packaging/$app_id.desktop" -t "$pkgdir/usr/share/applications/"
    install -Dm644 "packaging/$app_id.metainfo.xml" -t "$pkgdir/usr/share/metainfo/"
    install -Dm644 packaging/icons/hicolor/scalable/apps/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
    install -Dm644 packaging/icons/hicolor/symbolic/apps/*.svg -t "$pkgdir/usr/share/icons/hicolor/symbolic/apps/"

    install -Dm644 gnome-extension/*.js gnome-extension/metadata.json gnome-extension/LICENSE -t "$extension/"
    install -Dm644 gnome-extension/icons/*.svg -t "$extension/icons/"
    install -Dm644 gnome-extension/schemas/*.gschema.xml -t "$pkgdir/usr/share/glib-2.0/schemas/"

    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$_name/"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 gnome-extension/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-gnome-extension"
}
