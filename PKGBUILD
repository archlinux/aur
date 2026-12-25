# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=filmcraft-nightly-bin
pkgver=0.21.1.nightly.20261225.51714183710.1.gf34bf1353227
pkgrel=1
pkgdesc="FilmCraft video editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/filmcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/filmcraft/releases/download/v0.21.1-nightly.20261225.51714183710.1.gf34bf1353227/filmcraft-0.21.1-nightly.20261225.51714183710.1.gf34bf1353227-linux-x86_64-nightly.tar.gz")
sha256sums=('902af21dee316c70a6442bdaefdc150be5bf265abda506c0a5c3b8cf1e4e9267')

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
