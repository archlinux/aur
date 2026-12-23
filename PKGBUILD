# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=texturecraft-nightly-bin
pkgver=0.7.4.nightly.20261220.50589231628.1.g3102cd13e182
pkgrel=1
pkgdesc="TextureCraft 3D texture painting editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/texturecraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/texturecraft/releases/download/v0.7.4-nightly.20261220.50589231628.1.g3102cd13e182/texturecraft-0.7.4-nightly.20261220.50589231628.1.g3102cd13e182-linux-x86_64-nightly.tar.gz")
sha256sums=('2626a70f3075f65954312241fe4a7387394b09c0bcf8f8fd6bf23c444c1d7b3b')

package() {
    install -Dm755 "texturecraft" "$pkgdir/usr/bin/texturecraft-nightly"
    if [ -f "texturecraft-nightly.png" ]; then
        install -Dm644 "texturecraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/texturecraft-nightly.png"
    elif [ -f "texturecraft.png" ]; then
        install -Dm644 "texturecraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/texturecraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/texturecraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=TextureCraft Nightly
Exec=texturecraft-nightly %F
Icon=texturecraft-nightly
Terminal=false
Categories=Graphics;3DGraphics;
DESKTOP
}
