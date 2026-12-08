# Maintainer: Jon Kinney <jon@headway.io>
pkgname=hyprcorrect
pkgver=0.7.0
pkgrel=1
pkgdesc="Keyboard-driven desktop spelling and typo corrector (Hyprland-first)"
arch=('x86_64' 'aarch64')
url="https://github.com/jondkinney/hyprcorrect"
license=('MIT' 'Apache-2.0')
# !debug suppresses the split `hyprcorrect-debug` companion package
# so AUR helpers don't prompt for it on install.
options=(!debug)
depends=(
    'at-spi2-core'    # desktop text/caret access
    'gsettings-desktop-schemas' # persistent toolkit accessibility setup
    'python'         # explicit setup entry point and TUI bridge
    'dbus'            # synchronous Secret Service client
    'fontconfig'
    'freetype2'
    'hyprland'         # daemon registers its chord via `hyprctl bind`
    'libglvnd'         # OpenGL surface for the egui prefs window
    'libsecret'        # keyring backend the LLM API key lives in
    'libxkbcommon'     # explicit shortcut recording
    'wayland'
)
makedepends=(
    'cargo'
    'pkgconf'
)
optdepends=(
    'gnome-keyring: persistent LLM credential storage (or another Secret Service provider)'
    'polkit: authenticate explicit Docker actions when the system socket is restricted'
)
source=("$pkgname-$pkgver.tar.gz::https://github.com/jondkinney/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b3da65f9dcfe0188d17983b587095ce51c0793c22150b6b57296d3247adf7551')

prepare() {
    cd "$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    # Rewrite $srcdir out of compile-time paths embedded by env!() /
    # panic-site metadata so the packaged binary doesn't leak the
    # builder's cache path (and makepkg stops warning about it).
    export RUSTFLAGS="${RUSTFLAGS:-} --remap-path-prefix=$srcdir=/build"
    cargo build --frozen --release --bin hyprcorrect
}

check() {
    cd "$pkgname-$pkgver"
    export CARGO_HOME="$srcdir/cargo-home"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --release --workspace
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 "target/release/hyprcorrect" "$pkgdir/usr/bin/hyprcorrect"

    install -Dm644 "packaging/hyprcorrect.desktop" \
        "$pkgdir/usr/share/applications/hyprcorrect.desktop"

    install -Dm644 "assets/icons/hicolor/scalable/apps/hyprcorrect.svg" \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/hyprcorrect.svg"
    for size in 16 22 24 32 48 64 128 256 512; do
        install -Dm644 "assets/icons/hicolor/${size}x${size}/apps/hyprcorrect.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/hyprcorrect.png"
    done

    install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
    install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"

    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
