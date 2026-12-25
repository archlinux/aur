# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=cadcraft-nightly-bin
pkgver=0.22.1.nightly.20261225.51719955690.1.gad582b308112
pkgrel=1
pkgdesc="CADCraft CAD editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/cadcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/cadcraft/releases/download/v0.22.1-nightly.20261225.51719955690.1.gad582b308112/cadcraft-0.22.1-nightly.20261225.51719955690.1.gad582b308112-linux-x86_64-nightly.tar.gz")
sha256sums=('a4700be7905edd45e02ba73df15f23aa0084331c80b106f36b814ca22402ea28')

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
