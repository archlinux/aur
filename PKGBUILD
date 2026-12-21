# Maintainer: Offbeat <offbeatdx at pm dot me>
pkgname=spice2tux-bin
pkgver=2026.12.21.3
pkgrel=1
pkgdesc="Linux launcher and PipeWire/Wine runtime companion for upstream Spice2x (prebuilt)"
arch=('x86_64')
url="https://github.com/OffbeatDX/spice2tux"
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libpipewire' 'python' 'xdg-utils')
optdepends=(
    'wine: run spice64.exe (or use Steam Proton / Lutris Wine 10.1+)'
    'vulkan-icd-loader: Vulkan rendering for DXVK'
    'pipewire-audio: low-latency PipeWire ASIO bridge'
    'gst-plugins-good: in-game H.264 video playback'
    'gst-plugins-bad: in-game H.264 video playback'
    'gst-libav: in-game H.264 video playback'
    'pcsclite: smart card reader support (-scard)'
    'ccid: USB CCID smart card reader driver'
    'cabextract: DirectX June 2010 cabinet extraction'
    'kdialog: native KDE folder picker and error dialogs'
    'zenity: native GTK folder picker and error dialogs'
)
provides=("spice2tux=$pkgver")
conflicts=('spice2tux')
options=('!strip' '!debug')
_archive="spice2tux-$pkgver-linux-$CARCH.tar.gz"
source=("$url/releases/download/v$pkgver/$_archive")
sha256sums=('5ffcb1577d064e4c53531981dcd69e82ec166721b296a583105f9adf0832fc2b')

check() {
    [[ $("spice2tux-$pkgver-linux-$CARCH/bin/spice2tux" --version) == "spice2tux $pkgver" ]]
}

package() {
    cd "spice2tux-$pkgver-linux-$CARCH"
    local root="$pkgdir/usr/lib/spice2tux"

    install -Dm644 VERSION "$root/VERSION"
    install -Dm755 bin/spice2tux "$root/bin/spice2tux"
    install -Dm644 assets/spice2tux.svg "$root/assets/spice2tux.svg"

    install -d "$root/launcher/spice2tux"
    cp -a launcher/spice2tux/. "$root/launcher/spice2tux/"
    find "$root/launcher/spice2tux" -name '__pycache__' -exec rm -rf {} +
    python -m compileall -q -f -d /usr/lib/spice2tux/launcher "$root/launcher/spice2tux"

    install -Dm755 runtime/bin/spice2tux-pipewire "$root/runtime/bin/spice2tux-pipewire"
    install -Dm644 runtime/alsa.conf "$root/runtime/alsa.conf"
    local dll
    for dll in SpicePipeWireASIO.dll dsdmo.dll SpiceWMA.dll; do
        install -Dm755 "runtime/plugins/$dll" "$root/runtime/plugins/$dll"
    done
    install -Dm755 runtime/plugins/record/nvEncodeAPI64.dll \
        "$root/runtime/plugins/record/nvEncodeAPI64.dll"

    install -d "$pkgdir/usr/bin"
    ln -s ../lib/spice2tux/bin/spice2tux "$pkgdir/usr/bin/spice2tux"
    ln -s ../lib/spice2tux/runtime/bin/spice2tux-pipewire "$pkgdir/usr/bin/spice2tux-pipewire"

    install -Dm644 assets/spice2tux.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/spice2tux.svg"
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/spice2tux.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Spice2Tux
Comment=Run Spice2x arcade games on Linux
Exec=/usr/bin/spice2tux --setup
Icon=spice2tux
Categories=Game;Utility;
Terminal=false
StartupNotify=true
EOF

    install -Dm644 README.md "$pkgdir/usr/share/doc/spice2tux/README.md"
    install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/doc/spice2tux/THIRD_PARTY_NOTICES.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
}
