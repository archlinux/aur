# Maintainer: Luis Martinez <luis dot martinez at disroot dot org>
# Contributor: PandaDEV <contact@pandadev.net>

pkgname=dbdelve
pkgver=0.8.2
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
sha256sums=('5e73cd7e687ce716359bc7df8239f9bf39d97b76b3ab3b3a3904cb295d3ae7e7')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target host-tuple
}

build() {
    export CARGO_TARGET_DIR=target
    cd "$pkgname-$pkgver"
    CARGO_BUILD_JOBS=2 cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    CARGO_BUILD_JOBS=2 cargo test --frozen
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
