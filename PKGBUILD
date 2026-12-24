# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=wordcraft-nightly-bin
pkgver=0.22.0.nightly.20261224.51531957044.1.gc89ffc3523a8
pkgrel=1
pkgdesc="WordCraft word processor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/wordcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/wordcraft/releases/download/v0.22.0-nightly.20261224.51531957044.1.gc89ffc3523a8/wordcraft-0.22.0-nightly.20261224.51531957044.1.gc89ffc3523a8-linux-x86_64-nightly.tar.gz")
sha256sums=('c5de02f28a009a2befa1e5ce7842fba9465eb386d60bc0c2608aed6a3a4888a5')

package() {
    install -Dm755 "wordcraft" "$pkgdir/usr/bin/wordcraft-nightly"
    if [ -f "wordcraft-nightly.png" ]; then
        install -Dm644 "wordcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/wordcraft-nightly.png"
    elif [ -f "wordcraft.png" ]; then
        install -Dm644 "wordcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/wordcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/wordcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=WordCraft Nightly
Exec=wordcraft-nightly %F
Icon=wordcraft-nightly
Terminal=false
Categories=Office;WordProcessor;
DESKTOP
}
