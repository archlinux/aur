# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=deckcraft-nightly-bin
pkgver=0.21.0.nightly.20261227.52035347061.1.g5231addccf8a
pkgrel=1
pkgdesc="DeckCraft presentation editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/deckcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/deckcraft/releases/download/v0.21.0-nightly.20261227.52035347061.1.g5231addccf8a/deckcraft-0.21.0-nightly.20261227.52035347061.1.g5231addccf8a-linux-x86_64-nightly.tar.gz")
sha256sums=('8cafa6ffd78c3836fa46f9ee52eec57fda073db6e522e1b1afcc54e36df511f9')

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
