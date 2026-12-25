# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=materialcraft-nightly-bin
pkgver=0.5.0.nightly.20261225.51725143843.1.g90845e4bcf67
pkgrel=1
pkgdesc="MaterialCraft procedural material editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/materialcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/materialcraft/releases/download/v0.5.0-nightly.20261225.51725143843.1.g90845e4bcf67/materialcraft-0.5.0-nightly.20261225.51725143843.1.g90845e4bcf67-linux-x86_64-nightly.tar.gz")
sha256sums=('bd562e9a85fa2876808034bcea1f4cf804145ad5d0fa5011879774039b35c5cb')

package() {
    install -Dm755 "materialcraft" "$pkgdir/usr/bin/materialcraft-nightly"
    if [ -f "materialcraft-nightly.png" ]; then
        install -Dm644 "materialcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/materialcraft-nightly.png"
    elif [ -f "materialcraft.png" ]; then
        install -Dm644 "materialcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/materialcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/materialcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=MaterialCraft Nightly
Exec=materialcraft-nightly %F
Icon=materialcraft-nightly
Terminal=false
Categories=Graphics;3DGraphics;
DESKTOP
}
