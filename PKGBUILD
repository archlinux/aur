# Maintainer: rg-Sens Contributors
pkgname=rg-sens
pkgver=0.9.22
pkgrel=1
pkgdesc="A fast, customizable system monitoring dashboard for Linux"
arch=('x86_64')
url="https://github.com/hilgardt-collab/rg-Sens"
license=('MIT' 'Apache-2.0' 'OFL-1.1')
depends=(
    'gtk4'
    'cairo'
    'pango'
    'glib2'
    'hicolor-icon-theme'
    'webkitgtk-6.0'
)
makedepends=(
    'rust'
    'cargo'
    'pkgconf'
)
optdepends=(
    'nvidia-utils: NVIDIA GPU monitoring support'
)
install=rg-sens.install
# Disable makepkg's global LTO: -flto=auto leaks into the `ring` crate's C/asm
# objects and breaks the final link (same fix as rg-sens-git).
options=(!lto)
provides=('rg-sens')
conflicts=('rg-sens-git')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('d3f2153cd1ea214ab0dd2d30c4b8f0c3fece87718a1eb0d31bdb0130c59dce3f')

build() {
    cd "rg-Sens-$pkgver"

    # Build with all features
    # NVIDIA support requires nvidia-utils at runtime
    export CARGO_HOME="$srcdir/cargo"
    export RUSTUP_TOOLCHAIN=stable

    cargo build --release --locked
}

package() {
    cd "rg-Sens-$pkgver"

    # Install binary
    install -Dm755 "target/release/rg-sens" "$pkgdir/usr/bin/rg-sens"

    # Install desktop file
    install -Dm644 "data/com.github.rg-sens.desktop" \
        "$pkgdir/usr/share/applications/com.github.rg-sens.desktop"

    # Install icon
    install -Dm644 "rg-sens.png" \
        "$pkgdir/usr/share/icons/hicolor/256x256/apps/rg-sens.png"

    # Install metainfo
    install -Dm644 "data/rg-sens.metainfo.xml" \
        "$pkgdir/usr/share/metainfo/rg-sens.metainfo.xml"

    # Install examples
    install -d "$pkgdir/usr/share/rg-sens/examples"
    for f in examples/*.{html,css,js,json}; do
        [ -f "$f" ] && install -Dm644 "$f" "$pkgdir/usr/share/rg-sens/$f"
    done
    # Fonts the example templates load from next to themselves
    # (SIL Open Font License; each family carries its OFL.txt)
    cp -r examples/fonts "$pkgdir/usr/share/rg-sens/examples/"

    # Install documentation
    install -d "$pkgdir/usr/share/doc/rg-sens"
    install -Dm644 "docs/css-template-panel-guide.md" \
        "$pkgdir/usr/share/doc/rg-sens/css-template-panel-guide.md"
    install -Dm644 "README.md" \
        "$pkgdir/usr/share/doc/rg-sens/README.md"

    # Install license
    install -Dm644 "LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT" 2>/dev/null || true
    install -Dm644 "LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE" 2>/dev/null || true
}
