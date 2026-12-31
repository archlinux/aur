# Maintainer: Jahroots <216443+Jahroots@users.noreply.github.com>
pkgname=waywarden
pkgver=0.2.0
pkgrel=1
pkgdesc="Fill Bitwarden logins into the focused window on Sway, Hyprland and niri"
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
    'fuzzel: menu (fuzzel or rofi is required)'
    'rofi: menu (fuzzel or rofi is required)'
)
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('d4a40f0a33b9c8c22a74a7ca71b49def188677c0fde5a6f386ef2beb29d0df1c')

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
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
