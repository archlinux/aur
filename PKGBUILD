# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=photocraft-nightly-bin
pkgver=0.24.6.nightly.20261223.51386867024.1.g27daf5bb780c
pkgrel=1
pkgdesc="PhotoCraft image editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/photocraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/photocraft/releases/download/v0.24.6-nightly.20261223.51386867024.1.g27daf5bb780c/photocraft-0.24.6-nightly.20261223.51386867024.1.g27daf5bb780c-linux-x86_64-nightly.tar.gz")
sha256sums=('1f9e9894345012f284a9ce703c377f83c236b712400fdbcacebb2d098e738b0b')

package() {
    install -Dm755 "photocraft" "$pkgdir/usr/bin/photocraft-nightly"
    if [ -f "photocraft-nightly.png" ]; then
        install -Dm644 "photocraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/photocraft-nightly.png"
    elif [ -f "photocraft.png" ]; then
        install -Dm644 "photocraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/photocraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/photocraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=PhotoCraft Nightly
Exec=photocraft-nightly %F
Icon=photocraft-nightly
Terminal=false
Categories=Graphics;RasterGraphics;
DESKTOP
}
