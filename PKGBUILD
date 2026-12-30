# Maintainer: Peter Jackson <pete@peteonrails.com>
# Contributor: Carmine Paolino <carmine@paolino.me>
pkgname=voxtype
pkgver=2.0.0
pkgrel=1
pkgdesc="Push-to-talk voice-to-text for Linux (optimized for Wayland, works on X11)"
arch=('x86_64' 'aarch64')
url="https://voxtype.io"
license=('MIT')
depends=('alsa-lib' 'bash' 'curl' 'glibc' 'libgcc')
makedepends=(
    'cargo'
    'clang'
    'cmake'
    'git'
    'pkgconf'
    'gtk4'
    'gtk4-layer-shell'
    'wayland'
    'libxkbcommon'
)
optdepends=(
    'wtype: keyboard simulation for Wayland (recommended, best CJK support)'
    'dotool: keyboard simulation with layout support (KDE/GNOME compatible)'
    'ydotool: keyboard simulation fallback (X11/TTY support)'
    'wl-clipboard: Wayland clipboard support'
    'xdotool: X11 keyboard simulation'
    'xclip: X11 clipboard support'
    'libnotify: desktop notifications'
    'pipewire-alsa: ALSA compatibility for PipeWire'
    'pulseaudio-alsa: ALSA compatibility for PulseAudio'
    'vulkan-icd-loader: GPU acceleration via Vulkan (auto-detected at runtime) and native OSD rendering'
    'gtk4: GTK4 OSD frontend and meetings window'
    'gtk4-layer-shell: GTK4 OSD frontend'
    'cairo: GTK4 OSD frontend'
    'glib2: GTK4 OSD frontend'
    'wayland: native OSD frontend'
    'libxkbcommon: native OSD frontend'
    'libglvnd: OpenGL rendering for the native OSD frontend'
    'quickshell: Quickshell OSD frontend'
    'qt6-declarative: Quickshell OSD frontend'
    'ollama: local AI summarization for meeting mode'
    'libpulse: capture of the other side of a call in meeting mode (parec, pactl)'
    'ffmpeg: meeting audio import, retention and playback'
    'xdg-utils: open shared meetings and links from the meeting view'
    'bubblewrap: sandbox for the meeting assistant'
)
# voxtype-bin and voxtype-git already conflict with 'voxtype'; naming them
# here as well lets pacman offer the swap from either direction.
conflicts=('voxtype-bin' 'voxtype-bin-rc' 'voxtype-git')
backup=('etc/voxtype/config.toml')
options=('!lto' '!debug')
install=voxtype.install
validpgpkeys=(
    # Offline maintainer primary (Peter Jackson). Signs the source tarball and
    # cross-signed the CI primary below.
    'E79F5BAF8CD51A806AA27DBB7DA2709247D75BC6'
    # Voxtype CI release signing primary.
    '9CCF7915B750CAE8B095ED1AA3FC9F33FD209279'
)
source=(
    "$pkgname-$pkgver.tar.gz::https://github.com/peteonrails/voxtype/archive/refs/tags/v$pkgver.tar.gz"
    "$pkgname-$pkgver.tar.gz.asc::https://github.com/peteonrails/voxtype/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz.asc"
)
sha256sums=(
    '9362ca5f6870f6ce2dc68041c471ebce458007f065f69a03e0f3d331e9c5c677'
    'SKIP'
)

_cargo_in() {
    local _dir="$srcdir/$pkgname-$pkgver/$1"
    shift
    CARGO_TARGET_DIR="$_dir" CARGO_BUILD_BUILD_DIR="$_dir" cargo "$@"
}

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_HOME="$srcdir/cargo-home"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_HOME="$srcdir/cargo-home"
    export CARGO_PROFILE_RELEASE_LTO=thin
    export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=8
    export CC=clang
    export CXX=clang++
    export CMAKE_BUILD_PARALLEL_LEVEL="${CMAKE_BUILD_PARALLEL_LEVEL:-4}"
    export GIT_CEILING_DIRECTORIES="$srcdir"
    export RUSTFLAGS="${RUSTFLAGS} --remap-path-prefix=$srcdir/="
    export CFLAGS="${CFLAGS} -ffile-prefix-map=$srcdir/="
    export CXXFLAGS="${CXXFLAGS} -ffile-prefix-map=$srcdir/="

    # Unified 2.0 single binary: voxasr runtime-dispatches CPU SIMD kernels
    # and dlopens libvulkan.so.1 for GPU acceleration.
    _cargo_in target build --frozen --release --bin voxtype

    # Companion OSD frontends, audio bridge, and GTK4 meetings window build
    # separately so the daemon binary stays free of GTK4.
    _cargo_in target build --frozen --release \
        --bin voxtype-osd \
        --bin voxtype-osd-gtk4 \
        --bin voxtype-osd-native \
        --bin voxtype-osd-quickshell \
        --bin voxtype-audio-bridge \
        --bin voxtype-meetings-gtk4 \
        --features osd-gtk4,osd-native,meetings-gtk4

    # Man pages (compiles only clap and clap_mangen)
    _cargo_in target --frozen xtask man target/man
}

check() {
    cd "$pkgname-$pkgver"
    export XDG_RUNTIME_DIR="$srcdir/test-runtime"
    rm -rf "$XDG_RUNTIME_DIR"
    install -d -m 700 "$XDG_RUNTIME_DIR"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_HOME="$srcdir/cargo-home"
    export CC=clang
    export CXX=clang++
    export CMAKE_BUILD_PARALLEL_LEVEL="${CMAKE_BUILD_PARALLEL_LEVEL:-4}"
    export GIT_CEILING_DIRECTORIES="$srcdir"
    local _skip=()
    if ! bwrap --unshare-all --share-net --ro-bind / / --proc /proc --dev /dev true 2>/dev/null; then
        _skip=(--skip meeting::assistant::tests::codex_runs_in_a_jail_that_hides_home)
    fi
    _cargo_in target test --frozen --lib --tests \
        --features meetings-gtk4 -- "${_skip[@]}"
    _cargo_in target test --frozen --bins \
        --features osd-gtk4,osd-native,meetings-gtk4 -- "${_skip[@]}"
}

package() {
    cd "$pkgname-$pkgver"

    # Install unified 2.0 binary at /usr/lib/voxtype/voxtype and link
    # /usr/bin/voxtype in post_install/post_upgrade so 1.x upgrades and
    # switching between voxtype/voxtype-bin/voxtype-git never hit a pacman
    # file conflict.
    install -Dm755 target/release/voxtype \
        "$pkgdir/usr/lib/voxtype/voxtype"
    install -Dm755 -t "$pkgdir/usr/lib/voxtype" \
        target/release/voxtype-osd \
        target/release/voxtype-osd-gtk4 \
        target/release/voxtype-osd-native \
        target/release/voxtype-osd-quickshell \
        target/release/voxtype-meetings-gtk4
    install -Dm755 target/release/voxtype-audio-bridge \
        "$pkgdir/usr/bin/voxtype-audio-bridge"
    ln -s /usr/lib/voxtype/voxtype-osd "$pkgdir/usr/bin/voxtype-osd"

    local _tree _dest
    for _tree in quickshell:quickshell examples/osd-packages:osd examples/osd-recipes:osd-recipes \
        browser-extension/extension:browser-extension; do
        _dest="$pkgdir/usr/share/voxtype/${_tree#*:}"
        install -d "$_dest"
        cp -a "${_tree%%:*}/." "$_dest/"
        find "$_dest" -mindepth 1 \( -name '.*' -o -name '*~' \) -prune -exec rm -rf {} +
        find "$_dest" -type d -exec chmod 755 {} +
        find "$_dest" -type f -exec chmod 644 {} +
    done

    bash scripts/stage-omarchy-plugin.sh omarchy-plugin \
        "$pkgdir/usr/share/voxtype/omarchy-plugin"

    install -Dm755 packaging/scripts/voxtype-configure-launcher \
        "$pkgdir/usr/bin/voxtype-configure-launcher"
    install -Dm755 packaging/scripts/meeting-speaker-host \
        "$pkgdir/usr/lib/voxtype/meeting-speaker-host"
    install -Dm644 -t "$pkgdir/usr/share/applications" \
        packaging/voxtype-configure.desktop \
        packaging/voxtype.desktop \
        packaging/voxtype-meetings.desktop
    install -Dm644 assets/icon.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/voxtype.svg"
    install -Dm644 assets/icon.png \
        "$pkgdir/usr/share/icons/hicolor/128x128/apps/voxtype.png"
    install -Dm644 config/default.toml "$pkgdir/etc/voxtype/config.toml"
    install -Dm644 packaging/systemd/voxtype.service \
        "$pkgdir/usr/lib/systemd/user/voxtype.service"
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" \
        README.md docs/INSTALL.md THIRD_PARTY.md
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    install -Dm644 packaging/completions/voxtype.bash \
        "$pkgdir/usr/share/bash-completion/completions/voxtype"
    install -Dm644 packaging/completions/voxtype.zsh \
        "$pkgdir/usr/share/zsh/site-functions/_voxtype"
    install -Dm644 packaging/completions/voxtype.fish \
        "$pkgdir/usr/share/fish/vendor_completions.d/voxtype.fish"

    install -Dm644 -t "$pkgdir/usr/share/man/man1" target/man/*.1
}
