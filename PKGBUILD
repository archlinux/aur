# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=vectorcraft-nightly-bin
pkgver=0.27.0.nightly.20261223.51386875022.1.g4fb9c3339196
pkgrel=1
pkgdesc="VectorCraft vector illustration editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/vectorcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/vectorcraft/releases/download/v0.27.0-nightly.20261223.51386875022.1.g4fb9c3339196/vectorcraft-0.27.0-nightly.20261223.51386875022.1.g4fb9c3339196-linux-x86_64-nightly.tar.gz")
sha256sums=('77c9553bd7ed24c268a268b3a49f221b4e1b0d02044dc45930ecf717bbd9547d')

package() {
    install -Dm755 "vectorcraft" "$pkgdir/usr/bin/vectorcraft-nightly"
    if [ -f "vectorcraft-nightly.png" ]; then
        install -Dm644 "vectorcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/vectorcraft-nightly.png"
    elif [ -f "vectorcraft.png" ]; then
        install -Dm644 "vectorcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/vectorcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/vectorcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=VectorCraft Nightly
Exec=vectorcraft-nightly %F
Icon=vectorcraft-nightly
Terminal=false
Categories=Graphics;VectorGraphics;
DESKTOP
}
