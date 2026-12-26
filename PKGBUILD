# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=cadcraft-nightly-bin
pkgver=0.22.1.nightly.20261226.51872485957.1.gb6737ed9b8bd
pkgrel=1
pkgdesc="CADCraft CAD editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/cadcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/cadcraft/releases/download/v0.22.1-nightly.20261226.51872485957.1.gb6737ed9b8bd/cadcraft-0.22.1-nightly.20261226.51872485957.1.gb6737ed9b8bd-linux-x86_64-nightly.tar.gz")
sha256sums=('b660217a3442c09c879e2fbf10b3c8a8c544690ad3300df1885ad8d824a2d181')

package() {
    install -Dm755 "cadcraft" "$pkgdir/usr/bin/cadcraft-nightly"
    if [ -f "cadcraft-nightly.png" ]; then
        install -Dm644 "cadcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/cadcraft-nightly.png"
    elif [ -f "cadcraft.png" ]; then
        install -Dm644 "cadcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/cadcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/cadcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=CADCraft Nightly
Exec=cadcraft-nightly %F
Icon=cadcraft-nightly
Terminal=false
Categories=Graphics;Engineering;
DESKTOP
}
