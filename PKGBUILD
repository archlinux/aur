# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=anicraft-nightly-bin
pkgver=0.4.0.nightly.20261231.52869001918.1.gf61d51f8d7e0
pkgrel=1
pkgdesc="AniCraft 2D animation editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/anicraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/anicraft/releases/download/v0.4.0-nightly.20261231.52869001918.1.gf61d51f8d7e0/anicraft-0.4.0-nightly.20261231.52869001918.1.gf61d51f8d7e0-linux-x86_64-nightly.tar.gz")
sha256sums=('2ee185b3c8a3adf601d0ac78fcaaeef9ff8cabda8536d35dae12191df97d9c41')

package() {
    install -Dm755 "anicraft" "$pkgdir/usr/bin/anicraft-nightly"
    if [ -f "anicraft-nightly.png" ]; then
        install -Dm644 "anicraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/anicraft-nightly.png"
    elif [ -f "anicraft.png" ]; then
        install -Dm644 "anicraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/anicraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/anicraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=AniCraft Nightly
Exec=anicraft-nightly %F
Icon=anicraft-nightly
Terminal=false
Categories=Graphics;2DGraphics;
DESKTOP
}
