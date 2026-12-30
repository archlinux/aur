# Maintainer: Phusit Somboonyingsuk <lazykern@gmail.com>

pkgname=mprisence-desktop
pkgver=1.12.0
pkgrel=1
pkgdesc="Desktop window and system tray for mprisence"
arch=("x86_64")
url="https://github.com/lazykern/mprisence"
license=("MIT")
depends=("mprisence>=1.12.0" "dbus" "libgcc" "hicolor-icon-theme" "fontconfig" "libglvnd"
         "wayland" "libxkbcommon" "libxkbcommon-x11" "libx11" "libxcb" "libxcursor"
         "libxi" "xdg-utils")
makedepends=("cargo")
options=('!lto' '!debug')
conflicts=("mprisence-desktop-bin")
source=("mprisence-$pkgver.tar.gz::$url/archive/v${pkgver}.tar.gz")
sha256sums=('SKIP')

prepare() {
    cd "$srcdir/mprisence-${pkgver}"
    cargo fetch --locked
}

build() {
    cd "$srcdir/mprisence-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --profile desktop -p mprisence-desktop
}

check() {
    cd "$srcdir/mprisence-${pkgver}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen -p mprisence-desktop
}

package() {
    cd "$srcdir/mprisence-${pkgver}"
    local app_id=io.github.lazykern.mprisence
    install -Dm755 "target/desktop/mprisence-desktop" "$pkgdir/usr/bin/mprisence-desktop"
    install -Dm644 "packaging/desktop/$app_id.desktop" "$pkgdir/usr/share/applications/$app_id.desktop"
    install -Dm644 "packaging/desktop/$app_id.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$app_id.svg"
    install -Dm644 "packaging/desktop/$app_id.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/$app_id.png"
    install -Dm644 "packaging/desktop/$app_id.metainfo.xml" "$pkgdir/usr/share/metainfo/$app_id.metainfo.xml"
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
