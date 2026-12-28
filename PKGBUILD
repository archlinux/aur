# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=filmcraft-nightly-bin
pkgver=0.21.1.nightly.20261228.52214306584.1.gaaa70ec8a1fd
pkgrel=1
pkgdesc="FilmCraft video editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/filmcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/filmcraft/releases/download/v0.21.1-nightly.20261228.52214306584.1.gaaa70ec8a1fd/filmcraft-0.21.1-nightly.20261228.52214306584.1.gaaa70ec8a1fd-linux-x86_64-nightly.tar.gz")
sha256sums=('b726be86d670d7f30acb42b02aff8163483f87d3c3158b8e2a064063822dcd70')

package() {
    install -Dm755 "filmcraft" "$pkgdir/usr/bin/filmcraft-nightly"
    if [ -f "filmcraft-nightly.png" ]; then
        install -Dm644 "filmcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/filmcraft-nightly.png"
    elif [ -f "filmcraft.png" ]; then
        install -Dm644 "filmcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/filmcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/filmcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=FilmCraft Nightly
Exec=filmcraft-nightly %F
Icon=filmcraft-nightly
Terminal=false
Categories=AudioVideo;Video;AudioVideoEditing;
DESKTOP
}
