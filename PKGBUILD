# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=effectcraft-nightly-bin
pkgver=0.27.0.nightly.20261226.51881104258.1.g7433b23e9f4e
pkgrel=1
pkgdesc="EffectCraft motion graphics editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/effectcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/effectcraft/releases/download/v0.27.0-nightly.20261226.51881104258.1.g7433b23e9f4e/effectcraft-0.27.0-nightly.20261226.51881104258.1.g7433b23e9f4e-linux-x86_64-nightly.tar.gz")
sha256sums=('dead6097894d98ff67779a378b7827abd3c537235e0a8051220913839092a3de')

package() {
    install -Dm755 "effectcraft" "$pkgdir/usr/bin/effectcraft-nightly"
    if [ -f "effectcraft-nightly.png" ]; then
        install -Dm644 "effectcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/effectcraft-nightly.png"
    elif [ -f "effectcraft.png" ]; then
        install -Dm644 "effectcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/effectcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/effectcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=EffectCraft Nightly
Exec=effectcraft-nightly %F
Icon=effectcraft-nightly
Terminal=false
Categories=Graphics;AudioVideo;Video;
DESKTOP
}
