# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=lightcraft-nightly-bin
pkgver=0.24.0.nightly.20261228.52248509354.1.g14129a20a920
pkgrel=1
pkgdesc="LightCraft photo manager and RAW editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/lightcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/lightcraft/releases/download/v0.24.0-nightly.20261228.52248509354.1.g14129a20a920/lightcraft-0.24.0-nightly.20261228.52248509354.1.g14129a20a920-linux-x86_64-nightly.tar.gz")
sha256sums=('add5a01582d3f5eb3549053374d1abe3deabdbb8bff9b24fb6f2e7ce4f8b8348')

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
