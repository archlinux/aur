# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=designcraft-nightly-bin
pkgver=0.23.0.nightly.20261222.50977208586.1.g169992c7abef
pkgrel=1
pkgdesc="DesignCraft page layout editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/designcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/designcraft/releases/download/v0.23.0-nightly.20261222.50977208586.1.g169992c7abef/designcraft-0.23.0-nightly.20261222.50977208586.1.g169992c7abef-linux-x86_64-nightly.tar.gz")
sha256sums=('6890c6e3ecf906abcdabb5243b1527c56491fd50cfe48207d6eca85c9bfa98fb')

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
