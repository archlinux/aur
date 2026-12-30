# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=gridcraft-nightly-bin
pkgver=0.20.0.nightly.20261230.52671788598.1.ga1cb89cd1808
pkgrel=1
pkgdesc="GridCraft spreadsheet editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/gridcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/gridcraft/releases/download/v0.20.0-nightly.20261230.52671788598.1.ga1cb89cd1808/gridcraft-0.20.0-nightly.20261230.52671788598.1.ga1cb89cd1808-linux-x86_64-nightly.tar.gz")
sha256sums=('61b8513ba9e9e7d0f707845bf01b45938166bc31381d0d33f2d5426411d9a20a')

package() {
    install -Dm755 "gridcraft" "$pkgdir/usr/bin/gridcraft-nightly"
    if [ -f "gridcraft-nightly.png" ]; then
        install -Dm644 "gridcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/gridcraft-nightly.png"
    elif [ -f "gridcraft.png" ]; then
        install -Dm644 "gridcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/gridcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/gridcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=GridCraft Nightly
Exec=gridcraft-nightly %F
Icon=gridcraft-nightly
Terminal=false
Categories=Office;Spreadsheet;
DESKTOP
}
