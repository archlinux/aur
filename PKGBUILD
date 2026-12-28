# Maintainer: klpod221 <klpod221@gmail.com>
pkgname=kreq
pkgver=1.0.0
pkgrel=1
pkgdesc="Pure-Rust GPUI API client with collections, environments, and multi-format importers (built from source)"
arch=('x86_64' 'aarch64')
url="https://github.com/klpod221/kreq"
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'fontconfig' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'vulkan-icd-loader')
makedepends=('cargo' 'clang' 'cmake' 'pkgconf')
provides=('kreq')
conflicts=('kreq-bin')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('4f229769d32874528b25d8ab4ad3fb3a4ecc922b59532d30971f4c65d9da044a')

prepare() {
    cd "kreq-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "kreq-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p kreq-app
}

package() {
    cd "kreq-$pkgver"
    install -Dm755 target/release/kreq "$pkgdir/usr/bin/kreq"

    install -Dm644 packaging/linux/com.klpod221.KReq.desktop \
        "$pkgdir/usr/share/applications/com.klpod221.KReq.desktop"
    install -Dm644 packaging/linux/com.klpod221.KReq.metainfo.xml \
        "$pkgdir/usr/share/metainfo/com.klpod221.KReq.metainfo.xml"
    sed -i "s/@VERSION@/$pkgver/g; s/@DATE@/$(date -u +%Y-%m-%d)/g" \
        "$pkgdir/usr/share/metainfo/com.klpod221.KReq.metainfo.xml"

    install -Dm644 packaging/icons/kreq-256.png \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/com.klpod221.KReq.png"
    install -Dm644 packaging/icons/kreq-512.png \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/com.klpod221.KReq.png"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
