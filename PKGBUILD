# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=pdfcraft-nightly-bin
pkgver=0.23.2.nightly.20261223.51282902020.1.g49dcfc2a199c
pkgrel=1
pkgdesc="PdfCraft PDF editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/pdfcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/pdfcraft/releases/download/v0.23.2-nightly.20261223.51282902020.1.g49dcfc2a199c/pdfcraft-0.23.2-nightly.20261223.51282902020.1.g49dcfc2a199c-linux-x86_64-nightly.tar.gz")
sha256sums=('fd9294aa696f7e1d51838dd6f95f81be69c1697690a5d1bb10c03e7daee783ba')

package() {
    install -Dm755 "pdfcraft" "$pkgdir/usr/bin/pdfcraft-nightly"
    if [ -f "pdfcraft-nightly.png" ]; then
        install -Dm644 "pdfcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/pdfcraft-nightly.png"
    elif [ -f "pdfcraft.png" ]; then
        install -Dm644 "pdfcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/pdfcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/pdfcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=PdfCraft Nightly
Exec=pdfcraft-nightly %F
Icon=pdfcraft-nightly
Terminal=false
Categories=Office;Viewer;Graphics;
DESKTOP
}
