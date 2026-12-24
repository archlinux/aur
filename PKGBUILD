# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=figcraft-nightly-bin
pkgver=0.21.0.nightly.20261224.51492752730.1.g883e359ecd0c
pkgrel=1
pkgdesc="FigCraft interface design editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/figcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/figcraft/releases/download/v0.21.0-nightly.20261224.51492752730.1.g883e359ecd0c/figcraft-0.21.0-nightly.20261224.51492752730.1.g883e359ecd0c-linux-x86_64-nightly.tar.gz")
sha256sums=('178afa2603b0f1c66aff46a265e931ab4e124a55dd74ea783a2578322eb9db35')

package() {
    install -Dm755 "figcraft" "$pkgdir/usr/bin/figcraft-nightly"
    if [ -f "figcraft-nightly.png" ]; then
        install -Dm644 "figcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/figcraft-nightly.png"
    elif [ -f "figcraft.png" ]; then
        install -Dm644 "figcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/figcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/figcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=FigCraft Nightly
Exec=figcraft-nightly %F
Icon=figcraft-nightly
Terminal=false
Categories=Graphics;Development;
DESKTOP
}
