# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=anicraft-nightly-bin
pkgver=0.3.0.nightly.20261224.51471457727.1.gb7c4984d8405
pkgrel=1
pkgdesc="AniCraft 2D animation editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/anicraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/anicraft/releases/download/v0.3.0-nightly.20261224.51471457727.1.gb7c4984d8405/anicraft-0.3.0-nightly.20261224.51471457727.1.gb7c4984d8405-linux-x86_64-nightly.tar.gz")
sha256sums=('62cfcbfac216d9f3511fd1d8750cb7d8eab16ebe2e075d3fbbd08be8b713f0ba')

package() {
    install -Dm755 "anicraft" "$pkgdir/usr/bin/anicraft-nightly"
    if [ -f "anicraft-nightly.png" ]; then
        install -Dm644 "anicraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/anicraft-nightly.png"
    elif [ -f "anicraft.png" ]; then
        install -Dm644 "anicraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/anicraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/anicraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=AniCraft Nightly
Exec=anicraft-nightly %F
Icon=anicraft-nightly
Terminal=false
Categories=Graphics;2DGraphics;
DESKTOP
}
