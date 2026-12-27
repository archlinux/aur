# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=soundcraft-nightly-bin
pkgver=0.21.0.nightly.20261227.52063281721.1.g3f9992e5daae
pkgrel=1
pkgdesc="SoundCraft audio editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/soundcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/soundcraft/releases/download/v0.21.0-nightly.20261227.52063281721.1.g3f9992e5daae/soundcraft-0.21.0-nightly.20261227.52063281721.1.g3f9992e5daae-linux-x86_64-nightly.tar.gz")
sha256sums=('b967c090f3e3116256786a0927eeb2f832ea73e22cab35b7892d186ed340fd0f')

package() {
    install -Dm755 "soundcraft" "$pkgdir/usr/bin/soundcraft-nightly"
    if [ -f "soundcraft-nightly.png" ]; then
        install -Dm644 "soundcraft-nightly.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/soundcraft-nightly.png"
    elif [ -f "soundcraft.png" ]; then
        install -Dm644 "soundcraft.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/soundcraft-nightly.png"
    fi
    for lic in LICENSE-MIT LICENSE-APACHE; do
        [ -f "$lic" ] && install -Dm644 "$lic" "$pkgdir/usr/share/licenses/$pkgname/$lic"
    done
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        [ -f "$file" ] && install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/soundcraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=SoundCraft Nightly
Exec=soundcraft-nightly %F
Icon=soundcraft-nightly
Terminal=false
Categories=AudioVideo;Audio;
DESKTOP
}
