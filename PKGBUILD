# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: PandaDEV <contact@pandadev.net>

pkgname=dbdelve
pkgver=0.9.0
pkgrel=1
pkgdesc='A modern and performant database client for PostgreSQL, MySQL and SQLite'
arch=(x86_64 aarch64)
url='https://github.com/ShayanAbbas1/dbdelve'
license=('GPL-3.0-or-later AND MIT AND OFL-1.1')
depends=(glibc libgcc hicolor-icon-theme fontconfig libxcb libxkbcommon libxkbcommon-x11
         libglvnd vulkan-icd-loader wayland)
makedepends=(rustup)
optdepends=('org.freedesktop.secrets: store database passwords in a Secret Service keyring'
            'xdg-desktop-portal: file export dialogs')
options=(!lto !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('963dc4db094c11f7121b7eacc27ff4acd8d48cd452fcdb97b7ddb9c27e7dd6bc')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target host-tuple
}

build() {
    export CARGO_TARGET_DIR=target
    cd "$pkgname-$pkgver"
    CARGO_BUILD_JOBS=4 cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    CARGO_BUILD_JOBS=4 cargo test --frozen
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin/"
    install -Dm644 "assets/linux/$pkgname.desktop" -t "$pkgdir/usr/share/applications/"

    local size
    for size in 16 32 64 128 256 512; do
        install -Dm644 "assets/linux/icons/dbdelve-${size}.png" \
            "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/dbdelve.png"
    done

    install -Dm644 LICENSE NOTICES.md -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 licenses/OFL-1.1.txt -t "$pkgdir/usr/share/licenses/$pkgname/licenses/"
}
