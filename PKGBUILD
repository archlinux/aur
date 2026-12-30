# Maintainer: enesehs <enesehs@protonmail.com>
pkgname=konvert
pkgver=0.6.3
pkgrel=1
pkgdesc="Fast, lightweight, native right-click file converter and optimizer for Linux (Dolphin, Nautilus, Nemo, Thunar)"
arch=('x86_64' 'aarch64')
url="https://github.com/enesehs/konvert"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-svg' 'ffmpeg' 'imagemagick')
makedepends=('cargo' 'cmake' 'ninja' 'qt6-tools' 'extra-cmake-modules' 'kcoreaddons' 'kio')
optdepends=(
    'dolphin: KDE Plasma file manager context menu integration'
    'nemo: Cinnamon file manager context menu integration'
    'thunar: XFCE file manager context menu integration'
    'nautilus: GNOME file manager script integration'
    'libjxl: JPEG XL (cjxl/djxl) support'
    'poppler: PDF page rendering to images (pdftoppm)'
    'ghostscript: PDF compression (gs)'
    'libreoffice-fresh: DOCX/UDF to PDF conversion (soffice)'
    'potrace: Vector tracing for SVG output'
    'oxipng: Lossless PNG optimization'
    'qpdf: PDF page split and reorder'
    'python-nautilus: Dynamic cascading context menus in GNOME Files'
)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('50c716e95226107cf702b59b11ffef06d9621c7def3ce97bfd58219af1531e68')

build() {
    cd "$srcdir/$pkgname-$pkgver"
    cargo build --release --locked
    cmake -B gui/build -S gui -GNinja -DCMAKE_BUILD_TYPE=Release
    ninja -C gui/build
    cmake -B integration/kde/build -S integration/kde -GNinja -DCMAKE_BUILD_TYPE=Release
    ninja -C integration/kde/build
}

package() {
    cd "$srcdir/$pkgname-$pkgver"
    install -Dm755 "target/release/konvert" "$pkgdir/usr/bin/konvert"
    install -Dm755 "gui/build/konvert-settings" "$pkgdir/usr/bin/konvert-settings"
    install -Dm644 "data/desktop/io.github.enesehs.konvert.desktop" "$pkgdir/usr/share/applications/io.github.enesehs.konvert.desktop"
    install -Dm644 "data/metainfo/io.github.enesehs.konvert.metainfo.xml" "$pkgdir/usr/share/metainfo/io.github.enesehs.konvert.metainfo.xml"
    install -Dm644 "data/icons/logo.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/konvert.svg"
    install -Dm644 "data/icons/logo.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.enesehs.konvert.svg"
    install -Dm644 "data/icons/actions/konvert-symbolic.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/konvert-symbolic.svg"
    install -Dm644 data/icons/actions/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/actions/"
    install -Dm644 "data/mime/konvert-mime.xml" "$pkgdir/usr/share/mime/packages/konvert-mime.xml"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 data/man/konvert.1 "$pkgdir/usr/share/man/man1/konvert.1"

    # Shell completions
    "target/release/konvert" --completions bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/konvert"
    "target/release/konvert" --completions zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_konvert"
    "target/release/konvert" --completions fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/konvert.fish"

    # Install native KDE Plasma 6 Dolphin plugin (or fall back to .desktop ServiceMenus)
    if [ -f "integration/kde/build/konvertfileitemaction.so" ]; then
        install -Dm755 "integration/kde/build/konvertfileitemaction.so" "$pkgdir/usr/lib/qt6/plugins/kf6/kfileitemaction/konvertfileitemaction.so"
    else
        mkdir -p "$pkgdir/usr/share/kio/servicemenus"
        (
            _tmp_xdg="$(mktemp -d)"
            trap 'rm -rf "$_tmp_xdg"' EXIT
            XDG_CONFIG_HOME="$_tmp_xdg" "target/release/konvert" --sync-menu --menu-dir "$pkgdir/usr/share/kio/servicemenus" --menu-exec "konvert"
        )
        chmod 644 "$pkgdir/usr/share/kio/servicemenus"/*.desktop
    fi
}
