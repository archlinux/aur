# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=texturecraft-nightly-bin
pkgver=0.7.4.nightly.20261229.52461621062.1.gd81788b0e8e4
pkgrel=1
pkgdesc="TextureCraft 3D texture painting editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/texturecraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/texturecraft/releases/download/v0.7.4-nightly.20261229.52461621062.1.gd81788b0e8e4/texturecraft-0.7.4-nightly.20261229.52461621062.1.gd81788b0e8e4-linux-x86_64-nightly.tar.gz")
sha256sums=('96421cf6336e0e88421d84fcb9cafabab56c5d5e209276651d5ba3a7ba6a45a1')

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
