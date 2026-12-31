# Maintainer: Offbeat <offbeatdx at pm dot me>
pkgname=spice2tux-bin
pkgver=2026.12.31.2
pkgrel=1
pkgdesc="Linux launcher and PipeWire/Wine runtime companion for upstream spice2x (prebuilt)"
arch=('x86_64')
url="https://github.com/OffbeatDX/spice2tux"
license=('GPL-3.0-or-later')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libpipewire' 'libva' 'python' 'xdg-utils')
makedepends=('librsvg')
optdepends=(
    'wine: run spice64.exe (or use Steam Proton / Lutris Wine 10.1+)'
    'vulkan-icd-loader: Vulkan rendering for DXVK'
    'pipewire-audio: low-latency PipeWire ASIO bridge'
    'gst-plugins-good: in-game H.264 video playback'
    'gst-plugins-bad: in-game H.264 video playback'
    'gst-plugins-ugly: in-game sound (WMA) and WMV video playback'
    'gst-libav: in-game sound (WMA) and H.264 video playback'
    'pcsclite: smart card reader support (-scard)'
    'ccid: USB CCID smart card reader driver'
    'acsccid: ACS ACR122U/ACR1252U smart card reader driver'
    'cabextract: DirectX June 2010 cabinet extraction'
    'kdialog: native KDE folder picker and error dialogs'
    'zenity: native GTK folder picker and error dialogs'
)
provides=("spice2tux=$pkgver")
conflicts=('spice2tux')
options=('!strip' '!debug')
_id=io.github.offbeatdx.spice2tux
_archive="spice2tux-$pkgver-linux-$CARCH.tar.gz"
source=("$url/releases/download/v$pkgver/$_archive")
sha256sums=('6e0a1e4d0cf201a1a1ce9094691635f80dd1a1c0381c031f5c022e1b196a31e7')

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
    python -m compileall -q -f -d /usr/lib/spice2tux/launcher/spice2tux "$root/launcher/spice2tux"

    install -Dm755 runtime/bin/spice2tux-pipewire "$root/runtime/bin/spice2tux-pipewire"
    install -Dm755 runtime/bin/spice2tux-encoder "$root/runtime/bin/spice2tux-encoder"
    install -Dm755 runtime/bin/spice2tux-camera "$root/runtime/bin/spice2tux-camera"
    install -Dm755 runtime/lib/libspice2tux-pcsc-filter.so "$root/runtime/lib/libspice2tux-pcsc-filter.so"
    install -Dm644 runtime/alsa.conf "$root/runtime/alsa.conf"
    local dll
    for dll in SpicePipeWireASIO.dll dsdmo.dll x32/dsdmo.dll d3d10warp.dll SpiceWMA.dll SpiceXIF.dll SpiceREC.dll SpiceTouch.dll SpicePacing.dll SpiceCamera.dll; do
        install -Dm755 "runtime/plugins/$dll" "$root/runtime/plugins/$dll"
    done
    install -Dm755 runtime/plugins/record/nvEncodeAPI64.dll \
        "$root/runtime/plugins/record/nvEncodeAPI64.dll"

    install -d "$pkgdir/usr/bin"
    ln -s ../lib/spice2tux/bin/spice2tux "$pkgdir/usr/bin/spice2tux"
    ln -s ../lib/spice2tux/runtime/bin/spice2tux-pipewire "$pkgdir/usr/bin/spice2tux-pipewire"

    # Desktop entry
    if [[ -f "share/applications/$_id.desktop" ]]; then
        install -Dm644 "share/applications/$_id.desktop" "$pkgdir/usr/share/applications/$_id.desktop"
    else
        install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$_id.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Spice2Tux
GenericName=spice2x Launcher
Comment=Run spice2x arcade games on Linux
Exec=/usr/bin/spice2tux
Icon=$_id
Categories=Game;
Keywords=spice2x;arcade;bemani;iidx;sdvx;popn;wine;pipewire;
Terminal=false
StartupNotify=true
EOF
    fi

    # AppStream metadata
    if [[ -f "share/metainfo/$_id.metainfo.xml" ]]; then
        install -Dm644 "share/metainfo/$_id.metainfo.xml" "$pkgdir/usr/share/metainfo/$_id.metainfo.xml"
    else
        local rel_date
        rel_date=$(printf '%s' "$pkgver" | awk -F. '{printf "%04d-%02d-%02d", $1, $2, $3}')
        install -Dm644 /dev/stdin "$pkgdir/usr/share/metainfo/$_id.metainfo.xml" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<component type="desktop-application">
  <id>$_id</id>
  <metadata_license>CC0-1.0</metadata_license>
  <project_license>GPL-3.0-or-later</project_license>
  <url type="homepage">$url</url>
  <name>Spice2Tux</name>
  <summary>Run spice2x arcade games on Linux</summary>
  <developer id="io.github.offbeatdx">
    <name>Offbeat</name>
  </developer>
  <description>
    <p>
      Companion Linux launcher and Wine/PipeWire runtime manager for unmodified upstream
      spice2x. Keeps DXVK, DirectX June 2010 libraries, Wine prefixes, and plugins outside
      your game directories so Windows and Linux can share the same folders cleanly.
    </p>
    <ul>
      <li>Desktop launcher for managing saved games, settings, spicecfg, and shortcuts</li>
      <li>Built-in low-latency PipeWire ASIO bridge for ASIO and exclusive-WASAPI games</li>
      <li>Drop-in DirectSound FX (dsdmo.dll), WMAv2 keysound decoding, and optional Play Video recording</li>
      <li>Automatic 120 Hz display sync and portrait rotation across KDE, Hyprland, wlroots, GNOME, and X11</li>
      <li>Per-game desktop menu entries and Steam shortcut integration</li>
    </ul>
  </description>
  <launchable type="desktop-id">$_id.desktop</launchable>
  <icon type="stock">$_id</icon>
  <categories>
    <category>Game</category>
  </categories>
  <provides>
    <binary>spice2tux</binary>
    <binary>spice2tux-pipewire</binary>
  </provides>
  <supports>
    <control>pointing</control>
    <control>keyboard</control>
  </supports>
  <content_rating type="oars-1.1"/>
  <releases>
    <release version="$pkgver" date="$rel_date"/>
  </releases>
</component>
EOF
    fi

    # Hicolor icons (SVG + raster PNGs) with short-name symlinks for package managers & shortcuts
    install -Dm644 assets/spice2tux.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_id.svg"
    ln -s "$_id.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/spice2tux.svg"
    local size png
    if [[ -d share/icons/hicolor/256x256/apps ]]; then
        for png in share/icons/hicolor/*/apps/"$_id.png"; do
            install -Dm644 "$png" "$pkgdir/usr/$png"
        done
    else
        for size in 16 22 24 32 48 64 128 256 512; do
            install -d "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
            rsvg-convert -w "$size" -h "$size" assets/spice2tux.svg \
                -o "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/$_id.png"
        done
    fi
    for png in "$pkgdir"/usr/share/icons/hicolor/*/apps/"$_id.png"; do
        ln -s "$_id.png" "${png%/*}/spice2tux.png"
    done

    install -Dm644 README.md "$pkgdir/usr/share/doc/spice2tux/README.md"
    install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/doc/spice2tux/THIRD_PARTY_NOTICES.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
}
