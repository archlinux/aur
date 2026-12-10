# Maintainer: Garrett Stewart <zero@gr-p.com>
pkgname=deadsync-bin
pkgdesc='ITG/StepMania engine with Vulkan/OpenGL backends, focused on perfect sync and competitive-level performance - binary release'
url='https://github.com/pnn64/deadsync'
license=('GPL-3.0-only')
arch=('x86_64' 'aarch64')
provides=('deadsync')
conflicts=('deadsync' 'deadsync-git')
depends=(
    'vulkan-icd-loader'
    'libgl'
    'libudev.so'
    'libasound.so'
    'hicolor-icon-theme'
    'libxcb'
    'libdbus-1.so'
    # dlopen'd by winit; X11 is the fallback even in Wayland sessions
    'libx11'
    'libxcursor'
    'libxi'
    'libxkbcommon-x11'
)
optdepends=(
    'wayland: native Wayland session support'
    'libpulse: PulseAudio audio backend'
    'jack: JACK audio backend'
    'zenity: folder picker when the XDG portal is unavailable'
)
options=('!strip')
install="${pkgname}.install"

pkgver=0.6.1641
pkgrel=2

# NOTE: aarch64 releases use "arm64" in the asset filename, not "aarch64".
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/pnn64/deadsync/releases/download/v${pkgver}/deadsync-v${pkgver}-x86_64-linux.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/pnn64/deadsync/releases/download/v${pkgver}/deadsync-v${pkgver}-arm64-linux.tar.gz")
sha256sums_x86_64=('82a1226504b75e988a321c8e7fb592c1f4bfc251fdf4f05924652b2cbd850f3e')
sha256sums_aarch64=('e058b145d2ffbde311ebb6d0d7ba2d1393323a2899e8af34daa07f592d1dbf16')

package() {
    # The release tarball always extracts to a single "deadsync/" subdirectory.
    local _src="${srcdir}/deadsync"

    # portable.txt tells the game to resolve data paths relative to its own
    # directory instead of ~/.local/share/deadsync. Must not ship in an
    # installed package where user data lives in the home directory.
    rm -f "${_src}/portable.txt"

    install -dm755 "${pkgdir}/opt/deadsync"
    cp -a "${_src}/." "${pkgdir}/opt/deadsync/"
    chmod 755 "${pkgdir}/opt/deadsync/deadsync"

    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/deadsync" <<'EOF'
#!/bin/sh
# Packaged installs update through pacman; keep the in-game installer off.
ini="${XDG_DATA_HOME:-$HOME/.local/share}/deadsync/deadsync.ini"
if [ ! -e "$ini" ]; then
    mkdir -p "${ini%/*}" && printf '[Options]\nUpdaterInstallEnabled=0\n' > "$ini"
elif ! grep -qx 'UpdaterInstallEnabled=0' "$ini"; then
    sed -i --follow-symlinks '/^UpdaterInstallEnabled[[:space:]]*=/d; /^\[Options\]/a UpdaterInstallEnabled=0' "$ini"
fi
exec /opt/deadsync/deadsync "$@"
EOF


    install -Dm644 /dev/stdin \
        "${pkgdir}/usr/share/applications/deadsync.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=DeadSync
GenericName=Rhythm Game
Comment=ITG/StepMania engine focused on perfect sync and competitive performance
Exec=/usr/bin/deadsync
Icon=deadsync
Categories=Game;
Keywords=ITG;StepMania;rhythm;dance;
StartupNotify=true
Actions=OpenConfigDir;OpenSongsDir;

[Desktop Action OpenConfigDir]
Name=Open Config Directory
Icon=folder-build
Exec=sh -c 'DS="${XDG_DATA_HOME:-$HOME/.local/share}/deadsync"; mkdir -p "$DS" && xdg-open "$DS"'

[Desktop Action OpenSongsDir]
Name=Open Songs Directory
Icon=folder-music
Exec=sh -c 'DS="${XDG_DATA_HOME:-$HOME/.local/share}/deadsync/songs"; mkdir -p "$DS" && xdg-open "$DS"'
EOF

    local _icondir="${_src}/assets/graphics/icon"
    for _size in 16 24 32 48 64 96 128 256 512 1024; do
        install -Dm644 "${_icondir}/icon-${_size}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/deadsync.png"
    done
    install -Dm644 "${_icondir}/icon.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/deadsync.svg"

    [[ -f "${_src}/LICENSE" ]] && install -Dm644 "${_src}/LICENSE" \
        "${pkgdir}/usr/share/licenses/deadsync/LICENSE"
}
