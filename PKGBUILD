# Maintainer: klpod221 <klpod221@gmail.com>
pkgname=kerminal
pkgver=3.0.2
pkgrel=1
pkgdesc="GPU-accelerated terminal emulator and SSH manager with multi-device sync (built from source)"
arch=('x86_64' 'aarch64')
url="https://github.com/klpod221/kerminal"
license=('GPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'openssl' 'fontconfig' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11'
         'wayland' 'vulkan-icd-loader')
makedepends=('cargo' 'clang' 'cmake' 'pkgconf')
optdepends=('ttf-firacode-nerd: recommended default terminal font')
provides=('kerminal')
conflicts=('kerminal-bin')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a3ea7b2d5242a9687c75fb73b732302d28e5bebb2ac02c6404d6aecfbc96e079')

prepare() {
    cd "kerminal-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "kerminal-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p kerminal-app
}

package() {
    cd "kerminal-$pkgver"
    install -Dm755 target/release/kerminal "$pkgdir/usr/bin/kerminal"

    install -Dm644 packaging/linux/com.klpod221.Kerminal.desktop \
        "$pkgdir/usr/share/applications/com.klpod221.Kerminal.desktop"
    install -Dm644 packaging/linux/com.klpod221.Kerminal.metainfo.xml \
        "$pkgdir/usr/share/metainfo/com.klpod221.Kerminal.metainfo.xml"
    sed -i "s/@VERSION@/$pkgver/g; s/@DATE@/$(date -u +%Y-%m-%d)/g" \
        "$pkgdir/usr/share/metainfo/com.klpod221.Kerminal.metainfo.xml"

    install -Dm644 packaging/icons/kerminal-256.png \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/com.klpod221.Kerminal.png"
    install -Dm644 packaging/icons/kerminal-512.png \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/com.klpod221.Kerminal.png"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
