# Maintainer: Vladimir Alyamkin <ufna@ufna.dev>
pkgname=zerus-git
pkgver=0.49.0.r13171.g9ffd7bad5
pkgrel=1
pkgdesc='Agent development environment for AI coding agents across your machines'
arch=('x86_64')
url='https://github.com/ufna/zerus'
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3' 'gdk-pixbuf2' 'glib2' 'cairo' 'libsoup3'
         'alsa-lib' 'gstreamer' 'gst-plugins-base-libs'
         'libappindicator' 'dbus'
         'gst-plugins-base' 'gst-plugins-good' 'gst-plugins-bad' 'gst-plugins-ugly' 'gst-libav'
         'tmux>=3.7' 'openssh' 'python' 'curl' 'procps-ng' 'libgcc' 'libstdc++' 'glibc' 'hicolor-icon-theme' 'bash' 'tar')
makedepends=('git' 'rust' 'nodejs' 'npm')
checkdepends=('xorg-server-xvfb')
optdepends=('konsole: external KDE terminal integration'
            'wl-clipboard: clipboard transfers on Wayland'
            'xclip: clipboard transfers on X11'
            'nodejs: separately installed native agents and DeepSeek Harness'
            'npm: install Codex and DeepSeek Harness from Accounts'
            'git: Git repository and worktree features'
            'systemd: user service autostart and isolated DeepSeek scopes')
provides=("zerus=$pkgver" 'hgs' 'hgs-tray')
conflicts=('zerus' 'zerus-ade-bin')
options=('!lto' '!debug')
source=('zerus::git+https://github.com/ufna/zerus.git#branch=main')
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/zerus"
    printf '%s.r%s.g%s' "$(cat VERSION)" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "$srcdir/zerus"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')" \
        --manifest-path services/mobile/connector/Cargo.toml
    cargo fetch --locked --manifest-path client/src-tauri/Cargo.toml \
        --target "$(rustc -vV | sed -n 's/^host: //p')"
    (cd client && npm ci --no-audit --no-fund)
}

build() {
    cd "$srcdir/zerus"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR="$PWD/target"
    cargo build --frozen --release
    cargo build --frozen --release --manifest-path services/mobile/connector/Cargo.toml
    (cd client && npm exec -- tauri build --no-bundle \
        --config "$PWD/src-tauri/tauri.switch.linux.conf.json" --features video -- --frozen)
    python scripts/collect-licenses.py "$srcdir/licenses" \
        --manifest-path Cargo.toml --manifest-path services/mobile/connector/Cargo.toml \
        --manifest-path client/src-tauri/Cargo.toml --manifest-features client/src-tauri/Cargo.toml=video
}

check() {
    cd "$srcdir/zerus"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR="$PWD/target"
    cargo test --frozen --release
    # The drive-folder tests run the release CLI that build() made from this source.
    HGS_TEST_BIN="$CARGO_TARGET_DIR/release/hgs" \
    cargo test --frozen --release --manifest-path client/src-tauri/Cargo.toml --features video --lib
    # The journal handoff tests need a Python connector with aiohttp; CI runs them.
    cargo test --frozen --release --manifest-path services/mobile/connector/Cargo.toml \
        --lib --test config_vectors --test journal_vectors --test runtime_vectors --test mutations \
        --test launch_runtime --test binary
}

package() {
    cd "$srcdir/zerus"
    python scripts/package-linux.py --destdir "$pkgdir" \
        --cli target/release/hgs --gui target/release/hgs-tray \
        --connector target/release/zerus-mobile-connector \
        --licenses "$srcdir/licenses" --package-name "$pkgname"
}
