# Maintainer: Jahroots <216443+Jahroots@users.noreply.github.com>
pkgname=waywarden
pkgver=0.3.0
pkgrel=1
pkgdesc="Fill Bitwarden logins into the focused window on Sway, Hyprland, niri, KDE Plasma and GNOME"
arch=('x86_64')
url="https://github.com/Jahroots/waywarden"
license=('MIT')
depends=(
    'at-spi2-core'
    'glibc'
    'libgcc'
    'libnotify'
    'rbw'
    'wtype'
)
makedepends=('cargo')
optdepends=(
    'fuzzel: menu (fuzzel or rofi is required), not on GNOME'
    'rofi: menu (fuzzel or rofi is required)'
)
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('498acfe3ea813fbfc603bfd78b95e37c1ea68637d2c18437c3cddddb78de10e4')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 -t "$pkgdir/usr/bin" "target/release/$pkgname"
    install -Dm644 -t "$pkgdir/usr/share/applications" "assets/$pkgname.desktop"
    install -Dm644 -t "$pkgdir/usr/share/gnome-shell/extensions/$pkgname@jahroots.github.io" assets/gnome-extension/*
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
