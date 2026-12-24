# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=designcraft-nightly-bin
pkgver=0.23.0.nightly.20261224.51484162675.1.gd0e508ba117a
pkgrel=1
pkgdesc="DesignCraft page layout editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/designcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/designcraft/releases/download/v0.23.0-nightly.20261224.51484162675.1.gd0e508ba117a/designcraft-0.23.0-nightly.20261224.51484162675.1.gd0e508ba117a-linux-x86_64-nightly.tar.gz")
sha256sums=('a02136113ad378b225699613f97f8c7cfa1cde60371e435cd9005c1b4b27e8a6')

package() {
    install -Dm755 "designcraft" "$pkgdir/usr/bin/designcraft-nightly"
    if [ -f "designcraft-nightly.png" ]; then
        install -Dm644 "designcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/designcraft-nightly.png"
    elif [ -f "designcraft.png" ]; then
        install -Dm644 "designcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/designcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/designcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=DesignCraft Nightly
Exec=designcraft-nightly %F
Icon=designcraft-nightly
Terminal=false
Categories=Graphics;Publishing;
DESKTOP
}
