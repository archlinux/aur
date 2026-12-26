# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=craft-anything-nightly-bin
pkgver=0.7.0.nightly.20261225.51810730899.1.g1ef349279e54
pkgrel=1
pkgdesc="Craft Anything creative suite tool - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/craft-anything"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/craft-anything/releases/download/v0.7.0-nightly.20261225.51810730899.1.g1ef349279e54/craft-anything-0.7.0-nightly.20261225.51810730899.1.g1ef349279e54-linux-x86_64-nightly.tar.gz")
sha256sums=('eb980a997ef67099baac3c7149318ecd85ab1bb54164371118f8edc48f79a6f0')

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
