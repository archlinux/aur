# Maintainer: konung_yaropolk <yaro.andrianov@gmail.com>
# SPDX-License-Identifier: 0BSD
pkgname=fasttiff
pkgver=1.28.5
pkgrel=1
pkgdesc="Multi-frame TIFF viewer with ImageJ-compatible GPU rendering"
arch=('x86_64')
url="https://github.com/konung-yaropolk/FastTIFF"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'vulkan-icd-loader' 'vulkan-driver' 'libxkbcommon'
         'libxkbcommon-x11' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'wayland' 'fontconfig' 'zstd'
         'desktop-file-utils' 'hicolor-icon-theme' 'dbus' 'xdg-desktop-portal' 'xdg-desktop-portal-impl')
makedepends=('rust')
options=('!debug' 'strip')
source=("$url/releases/download/v1.28.5/FastTIFF-$pkgver.tar.gz")
sha256sums=('aee5c9b16e13b4e6e526c787a6e87dcf747a50f1064e189e50c927e297c76b3f')

prepare() {
    cd "FastTIFF-$pkgver"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
    cd "FastTIFF-$pkgver"
    export CARGO_TARGET_DIR=target
    export ZSTD_SYS_USE_PKG_CONFIG=1
    cargo build --frozen --release -p FastTIFF --no-default-features --features renderer-wgpu,builtin-plugins
}

package() {
    cd "FastTIFF-$pkgver"
    install -Dm755 target/release/FastTIFF "$pkgdir/usr/bin/FastTIFF"
    ln -s FastTIFF "$pkgdir/usr/bin/fasttiff"
    install -Dm644 FastTIFF/packaging/fasttiff.desktop "$pkgdir/usr/share/applications/fasttiff.desktop"
    local size
    for size in 16 32 48 64 128 256; do
        install -Dm644 "FastTIFF/icon/icon${size}.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/fasttiff.png"
    done
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
