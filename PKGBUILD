# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=deckcraft-nightly-bin
pkgver=0.20.0.nightly.20261222.50941015367.1.g54bbcbda07f9
pkgrel=1
pkgdesc="DeckCraft presentation editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/deckcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/deckcraft/releases/download/v0.20.0-nightly.20261222.50941015367.1.g54bbcbda07f9/deckcraft-0.20.0-nightly.20261222.50941015367.1.g54bbcbda07f9-linux-x86_64-nightly.tar.gz")
sha256sums=('57f70105c663f6be13e079827de36f8acc65fb8a9a93ad8f2c568c0e5ce84eac')

package() {
    install -Dm755 "deckcraft" "$pkgdir/usr/bin/deckcraft-nightly"
    if [ -f "deckcraft-nightly.png" ]; then
        install -Dm644 "deckcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/deckcraft-nightly.png"
    elif [ -f "deckcraft.png" ]; then
        install -Dm644 "deckcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/deckcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/deckcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=DeckCraft Nightly
Exec=deckcraft-nightly %F
Icon=deckcraft-nightly
Terminal=false
Categories=Office;Presentation;
DESKTOP
}
