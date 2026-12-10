# Maintainer: Garrett Stewart <zero@gr-p.com>
pkgname=deadsync
pkgdesc='ITG/StepMania engine with Vulkan/OpenGL backends, focused on perfect sync and competitive-level performance'
url='https://github.com/pnn64/deadsync'
license=('GPL-3.0-only')
arch=('x86_64' 'aarch64')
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
makedepends=(
    'cargo'
    'cmake'
    'ninja'
    'vulkan-headers'
    'pkg-config'
    'rsync'
)
options=('!lto' '!debug' '!strip')
install="${pkgname}.install"

pkgver=0.6.1641
pkgrel=2

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/pnn64/deadsync/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('17a7b5511f462931e42e1937f091a5de6d8d39bf0f912883b466d72d8f1d10a9')

prepare() {
    cd "${srcdir}/deadsync-${pkgver}"

    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "${srcdir}/deadsync-${pkgver}"

    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    unset CFLAGS CXXFLAGS
    # aws-lc-sys auto-adopts a system AWS-LC; -L/usr/lib from libdbus-sys then
    # resolves -lcrypto to OpenSSL and the link fails. Build the vendored copy.
    export AWS_LC_SYS_USE_SYSTEM=0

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

    rsync -a --no-links \
        --exclude=src \
        --exclude=target \
        --exclude=.git \
        --exclude=.github \
        --exclude=tests \
        --exclude=docs \
        --exclude=scripts \
        --exclude=portable.txt \
        --exclude=Cargo.toml \
        --exclude=Cargo.lock \
        --exclude=build.rs \
        --exclude=flake.nix \
        --exclude=flake.lock \
        --exclude=.editorconfig \
        --exclude=.gitignore \
        --exclude=TRANSLATION_STATUS.md \
        . "${pkgdir}/opt/deadsync/"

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
