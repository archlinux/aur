# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=deckcraft-nightly-bin
pkgver=0.20.0.nightly.20261225.51698577701.1.g9b308ec5f201
pkgrel=1
pkgdesc="DeckCraft presentation editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/deckcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/deckcraft/releases/download/v0.20.0-nightly.20261225.51698577701.1.g9b308ec5f201/deckcraft-0.20.0-nightly.20261225.51698577701.1.g9b308ec5f201-linux-x86_64-nightly.tar.gz")
sha256sums=('a1716011fc6a22a847b4bc3dea6590a2b40ded83e58a37c4360d8aa2ea63130e')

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
