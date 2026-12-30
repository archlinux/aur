# Maintainer: enesehs <enesehs@protonmail.com>
pkgname=konvert-bin
pkgver=0.6.3
pkgrel=2
pkgdesc="Fast, lightweight, native right-click file converter and optimizer for Linux (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/enesehs/konvert"
license=('GPL-3.0-or-later')
depends=('qt6-base' 'qt6-svg' 'ffmpeg' 'imagemagick')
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
provides=('konvert')
conflicts=('konvert')
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/konvert-v$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/konvert-v$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('4bac108c7fc2003db90f2c49a4bfd928c37bc89235f4a3b781f35c95da7b0417')
sha256sums_aarch64=('6e7ed25beaf39856871418210adf970a0f2a122fc8ab451fd0645ef9e41ca66c')

package() {
    local pkg_dir="$srcdir/konvert-v${pkgver}-linux-${CARCH}"
    cd "$pkg_dir"

    install -Dm755 "konvert" "$pkgdir/usr/bin/konvert"
    install -Dm755 "konvert-settings" "$pkgdir/usr/bin/konvert-settings"
    install -Dm644 "data/desktop/io.github.enesehs.konvert.desktop" "$pkgdir/usr/share/applications/io.github.enesehs.konvert.desktop"
    install -Dm644 "data/metainfo/io.github.enesehs.konvert.metainfo.xml" "$pkgdir/usr/share/metainfo/io.github.enesehs.konvert.metainfo.xml"
    install -Dm644 "data/icons/logo.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/konvert.svg"
    install -Dm644 "data/icons/logo.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.enesehs.konvert.svg"
    install -Dm644 "data/icons/actions/konvert-symbolic.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/konvert-symbolic.svg"
    install -Dm644 data/icons/actions/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/actions/"
    install -Dm644 "data/mime/konvert-mime.xml" "$pkgdir/usr/share/mime/packages/konvert-mime.xml"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "data/man/konvert.1" "$pkgdir/usr/share/man/man1/konvert.1"

    "./konvert" --completions bash | install -Dm644 /dev/stdin "$pkgdir/usr/share/bash-completion/completions/konvert"
    "./konvert" --completions zsh | install -Dm644 /dev/stdin "$pkgdir/usr/share/zsh/site-functions/_konvert"
    "./konvert" --completions fish | install -Dm644 /dev/stdin "$pkgdir/usr/share/fish/vendor_completions.d/konvert.fish"

    # Install native KDE Plasma 6 Dolphin plugin (or fall back to .desktop ServiceMenus)
    if [ -f "konvertfileitemaction.so" ]; then
        install -Dm755 "konvertfileitemaction.so" "$pkgdir/usr/lib/qt6/plugins/kf6/kfileitemaction/konvertfileitemaction.so"
    else
        mkdir -p "$pkgdir/usr/share/kio/servicemenus"
        (
            _tmp_xdg="$(mktemp -d)"
            trap 'rm -rf "$_tmp_xdg"' EXIT
            XDG_CONFIG_HOME="$_tmp_xdg" "./konvert" --sync-menu --menu-dir "$pkgdir/usr/share/kio/servicemenus" --menu-exec "konvert"
        )
        chmod 644 "$pkgdir/usr/share/kio/servicemenus"/*.desktop
    fi
}
