# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=figcraft-nightly-bin
pkgver=0.21.0.nightly.20270101.53076743110.1.gef4bc8ec0715
pkgrel=1
pkgdesc="FigCraft interface design editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/figcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/figcraft/releases/download/v0.21.0-nightly.20270101.53076743110.1.gef4bc8ec0715/figcraft-0.21.0-nightly.20270101.53076743110.1.gef4bc8ec0715-linux-x86_64-nightly.tar.gz")
sha256sums=('5e4bb403e20539beabbc7cd427dd1c550ce4cff6f16ba5f45b1dd9b5f43ae3f7')

package() {
    install -Dm755 "figcraft" "$pkgdir/usr/bin/figcraft-nightly"
    if [ -f "figcraft-nightly.png" ]; then
        install -Dm644 "figcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/figcraft-nightly.png"
    elif [ -f "figcraft.png" ]; then
        install -Dm644 "figcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/figcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/figcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=FigCraft Nightly
Exec=figcraft-nightly %F
Icon=figcraft-nightly
Terminal=false
Categories=Graphics;Development;
DESKTOP
}
