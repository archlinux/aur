# Maintainer: Garrett Stewart <zero@gr-p.com>
pkgname=deadsync
pkgdesc='ITG/StepMania engine with Vulkan/OpenGL backends, focused on perfect sync and competitive-level performance'
url='https://github.com/pnn64/deadsync'
license=('GPL-3.0-only')
arch=('x86_64' 'aarch64')
depends=(
    'vulkan-icd-loader'
    'libegl'
    'libudev.so'
    'alsa-lib'
    'hicolor-icon-theme'
    'libxcb'
    'libdbus-1.so'
    # dlopen'd; Wayland if WAYLAND_DISPLAY is set, else X11, with no fallback between them
    'wayland'
    'libx11'
    'libxkbcommon'
    'libxrandr'
)
optdepends=(
    'libpulse: PulseAudio audio backend'
    'jack: JACK audio backend'
    'zenity: folder picker when the XDG portal is unavailable'
)
makedepends=(
    'cargo'
)
options=('!lto' '!debug' '!strip')
install="${pkgname}.install"

pkgver=0.6.1698
pkgrel=1

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/pnn64/deadsync/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('7e6d61d849f6d76186a614b4bdf897a4e56b66925bc783f57cdd003b19325218')

prepare() {
    cd "${srcdir}/deadsync-${pkgver}"

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}/deadsync-${pkgver}"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target

    export RUSTFLAGS="${RUSTFLAGS} \
        --remap-path-prefix=${srcdir}=/build/source \
        --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=/build/cargo"

    cargo build --frozen --release
}

package() {
    cd "${srcdir}/deadsync-${pkgver}"

    install -dm755 "${pkgdir}/opt/deadsync"

    install -Dm755 "target/release/deadsync" \
        "${pkgdir}/opt/deadsync/deadsync"

    # Same file set as upstream's scripts/package-linux-release.sh, minus
    # portable.txt, so source and -bin installs are interchangeable.
    cp -r assets songs courses README.md LICENSE "${pkgdir}/opt/deadsync/"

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

    local _icondir="assets/graphics/icon"
    for _size in 16 24 32 48 64 96 128 256 512 1024; do
        install -Dm644 "${_icondir}/icon-${_size}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/deadsync.png"
    done
    install -Dm644 "${_icondir}/icon.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/deadsync.svg"

    install -Dm644 LICENSE \
        "${pkgdir}/usr/share/licenses/deadsync/LICENSE"
}
