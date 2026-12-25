# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=photocraft-nightly-bin
pkgver=0.24.6.nightly.20261225.51728791796.1.g3d27be07e0fa
pkgrel=1
pkgdesc="PhotoCraft image editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/photocraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/photocraft/releases/download/v0.24.6-nightly.20261225.51728791796.1.g3d27be07e0fa/photocraft-0.24.6-nightly.20261225.51728791796.1.g3d27be07e0fa-linux-x86_64-nightly.tar.gz")
sha256sums=('8c4dc3dc19f88a67c4eab8846e016b03a49b1da9ae094e7f518b7dd263771b7f')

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
