# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=deckcraft-nightly-bin
pkgver=0.20.0.nightly.20261224.51478714591.1.gd188f9f87582
pkgrel=1
pkgdesc="DeckCraft presentation editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/deckcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/deckcraft/releases/download/v0.20.0-nightly.20261224.51478714591.1.gd188f9f87582/deckcraft-0.20.0-nightly.20261224.51478714591.1.gd188f9f87582-linux-x86_64-nightly.tar.gz")
sha256sums=('bd7c8fb5632a3b55b220f64c9912a92695c60a27ee4e98b278871fe437a97f93')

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
