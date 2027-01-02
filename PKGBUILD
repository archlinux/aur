# Maintainer: Constantine Magnus <https://github.com/constantinemagnus>

pkgname=candela
pkgver=0.6.0
pkgrel=1
pkgdesc='Fast Rust image viewer for HDR, animations, AVIF, JPEG XL, and HEIC'
arch=('x86_64' 'aarch64')
url='https://github.com/constantinemagnus/candela'
license=('GPL-3.0-only')
depends=(
    'dav1d'
    'glibc'
    'hicolor-icon-theme'
    'libgcc'
    'libheif>=1.23'
    'libstdc++'
    'libxkbcommon'
    'vulkan-icd-loader'
    'wayland'
)
makedepends=(
    'cargo'
    'clang'
    'pkgconf'
)
optdepends=(
    'fontconfig: system and family font lookup via theme.toml'
    'vulkan-driver: Vulkan GPU driver for rendering'
    'xdg-desktop-portal: native file picker dialog'
)
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6f1c181f61434fc8771790ad04cab93bcd147d0bb5320ffb8042e1a5db3a21e0')

prepare() {
    cd "$pkgname-$pkgver"
    export CARGO_TARGET_DIR=target
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --features heic
}

package() {
    cd "$pkgname-$pkgver"
    local app_id='io.github.constantinemagnus.candela'

    install -Dm755 target/release/candela "$pkgdir/usr/bin/candela"
    install -Dm644 \
        "packaging/linux/${app_id}.desktop" \
        "$pkgdir/usr/share/applications/${app_id}.desktop"
    install -Dm644 \
        "packaging/linux/${app_id}.metainfo.xml" \
        "$pkgdir/usr/share/metainfo/${app_id}.metainfo.xml"

    install -Dm644 \
        assets/icons/candela.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/${app_id}.svg"
    install -Dm644 \
        assets/icons/candela.png \
        "$pkgdir/usr/share/icons/hicolor/512x512/apps/${app_id}.png"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 COPYRIGHT "$pkgdir/usr/share/licenses/$pkgname/COPYRIGHT"
    install -Dm644 \
        docs/legal/THIRD-PARTY-LICENSES.html \
        "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-LICENSES.html"

    install -Dm644 FORK.md "$pkgdir/usr/share/doc/$pkgname/FORK.md"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}
