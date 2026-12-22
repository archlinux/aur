# Maintainer: Leonardo Berbert <leo4berbert@gmail.com>

pkgname=wayreaper
# NOTE: the AUR workflow (.github/workflows/aur.yml) sets pkgver and sha256sums from the
# release tag; edit them by hand only for a local test.
pkgver=0.1.0
pkgrel=1
pkgdesc="The missing xkill for Wayland: select, inspect and terminate windows (Niri, KDE, GNOME, Hyprland, Sway, COSMIC)"
arch=('x86_64' 'aarch64')
url="https://github.com/leoberbert/wayreaper"
license=('MIT')
depends=('glibc' 'gcc-libs')
# `dbus` provides dbus-daemon, which the notification tests start privately.
makedepends=('cargo' 'dbus')
optdepends=(
    'gnome-shell: GNOME backend (enable the bundled extension, see docs/GNOME.md)'
    'notification-daemon: shows the --notify results (mako, dunst, swaync, GNOME and KDE provide one)'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f8636e3ac97927daa8f00b0c8ee0751703444713c38b77340ce07cc45306a3fe')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --all-features
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/wayreaper "$pkgdir/usr/bin/wayreaper"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"
    install -Dm644 docs/*.md -t "$pkgdir/usr/share/doc/$pkgname/docs"

    install -Dm644 packaging/wayreaper.desktop -t "$pkgdir/usr/share/applications"
    local size
    for size in 512 256 128 64 48; do
        install -Dm644 "assets/icons/hicolor/${size}x${size}/apps/wayreaper.png" \
            -t "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps"
    done

    # GNOME Shell extension; the user still enables it (docs/GNOME.md).
    local uuid="wayreaper@leoberbert.github.io"
    install -Dm644 "integrations/gnome/$uuid/"* -t "$pkgdir/usr/share/gnome-shell/extensions/$uuid"
}
