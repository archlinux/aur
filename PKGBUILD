# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=pdfcraft-nightly-bin
pkgver=0.23.2.nightly.20261225.51752527494.1.g5843caa8a976
pkgrel=1
pkgdesc="PdfCraft PDF editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/pdfcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/pdfcraft/releases/download/v0.23.2-nightly.20261225.51752527494.1.g5843caa8a976/pdfcraft-0.23.2-nightly.20261225.51752527494.1.g5843caa8a976-linux-x86_64-nightly.tar.gz")
sha256sums=('b544183da15f4881d34fdcdefb9f377f4f8684bfc1afcde86634208a6786c080')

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
