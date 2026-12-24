# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=lightcraft-nightly-bin
pkgver=0.23.0.nightly.20261224.51511594153.1.g7f1704cfd53e
pkgrel=1
pkgdesc="LightCraft photo manager and RAW editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/lightcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/lightcraft/releases/download/v0.23.0-nightly.20261224.51511594153.1.g7f1704cfd53e/lightcraft-0.23.0-nightly.20261224.51511594153.1.g7f1704cfd53e-linux-x86_64-nightly.tar.gz")
sha256sums=('581b234da3994c259444dad9e248a9b4159906a22531ab56ad51b0150d897a9a')

package() {
    install -Dm755 "lightcraft" "$pkgdir/usr/bin/lightcraft-nightly"
    if [ -f "lightcraft-nightly.png" ]; then
        install -Dm644 "lightcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/lightcraft-nightly.png"
    elif [ -f "lightcraft.png" ]; then
        install -Dm644 "lightcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/lightcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/lightcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=LightCraft Nightly
Exec=lightcraft-nightly %F
Icon=lightcraft-nightly
Terminal=false
Categories=Graphics;Photography;
DESKTOP
}
