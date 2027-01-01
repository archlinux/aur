# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=craft-anything-nightly-bin
pkgver=0.8.0.nightly.20270101.53107475032.1.g496d42c751dc
pkgrel=1
pkgdesc="Craft Anything creative suite tool - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/craft-anything"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/craft-anything/releases/download/v0.8.0-nightly.20270101.53107475032.1.g496d42c751dc/craft-anything-0.8.0-nightly.20270101.53107475032.1.g496d42c751dc-linux-x86_64-nightly.tar.gz")
sha256sums=('bbe1326a87652f59d3d3dd5915410d100ae3f192838cf8bc2c6696cdcafa323b')

package() {
    install -Dm755 "craft-anything" "$pkgdir/usr/bin/craft-anything-nightly"
    if [ -f "craft-anything-nightly.png" ]; then
        install -Dm644 "craft-anything-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/craft-anything-nightly.png"
    elif [ -f "craft-anything.png" ]; then
        install -Dm644 "craft-anything.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/craft-anything-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/craft-anything-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=Craft Anything Nightly
Exec=craft-anything-nightly %F
Icon=craft-anything-nightly
Terminal=false
Categories=Graphics;Utility;
DESKTOP
}
