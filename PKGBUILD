# Maintainer: klpod221 <klpod221@gmail.com>
pkgname=kbox
pkgver=1.0.1
pkgrel=1
pkgdesc="Modern local-first desktop mail client built with Tauri v2, Vue 3, and Rust (built from source)"
arch=('x86_64' 'aarch64')
url="https://github.com/klpod221/kbox"
license=('GPL-3.0-or-later')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'openssl' 'librsvg' 'glibc' 'gcc-libs')
makedepends=('cargo' 'nodejs' 'npm' 'pkgconf')
provides=('kbox')
conflicts=('kbox-bin')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e63cb886faf672b3c298aae0b5f9e3f266d66e202e670ec6e5a7e438683f978f')

prepare() {
    cd "kbox-$pkgver"
    npm ci
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "kbox-$pkgver"
    npm run build
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p kbox-app
}

package() {
    cd "kbox-$pkgver"
    install -Dm755 target/release/kbox "$pkgdir/usr/bin/kbox"

    install -Dm644 packaging/linux/com.klpod221.KBox.desktop \
        "$pkgdir/usr/share/applications/com.klpod221.KBox.desktop"
    install -Dm644 packaging/linux/com.klpod221.KBox.metainfo.xml \
        "$pkgdir/usr/share/metainfo/com.klpod221.KBox.metainfo.xml"
    sed -i "s/@VERSION@/$pkgver/g; s/@DATE@/$(date -u +%Y-%m-%d)/g" \
        "$pkgdir/usr/share/metainfo/com.klpod221.KBox.metainfo.xml"

    install -Dm644 src-tauri/icons/128x128.png \
        "$pkgdir/usr/share/icons/hicolor/128x128/apps/com.klpod221.KBox.png"
    install -Dm644 src-tauri/icons/128x128@2x.png \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/com.klpod221.KBox.png"
    install -Dm644 src-tauri/icons/icon.png \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/com.klpod221.KBox.png"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
