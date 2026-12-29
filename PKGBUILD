# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=deckcraft-nightly-bin
pkgver=0.21.0.nightly.20261229.52422558183.1.g4daa5f9d6bdd
pkgrel=1
pkgdesc="DeckCraft presentation editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/deckcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/deckcraft/releases/download/v0.21.0-nightly.20261229.52422558183.1.g4daa5f9d6bdd/deckcraft-0.21.0-nightly.20261229.52422558183.1.g4daa5f9d6bdd-linux-x86_64-nightly.tar.gz")
sha256sums=('f6b5dde744106584444395d31ef6dc06f0450557a0170f329af7b6b16388f185')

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
