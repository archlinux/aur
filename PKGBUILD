# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=soundcraft-nightly-bin
pkgver=0.21.0.nightly.20261222.50981874780.1.gf3897b1ebe4e
pkgrel=1
pkgdesc="SoundCraft audio editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/soundcraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
source=("https://github.com/storytold/soundcraft/releases/download/v0.21.0-nightly.20261222.50981874780.1.gf3897b1ebe4e/soundcraft-0.21.0-nightly.20261222.50981874780.1.gf3897b1ebe4e-linux-x86_64-nightly.tar.gz")
sha256sums=('9ab565989e5ff2cc8f64e0f8b74229fd246ac103129a7703bb86aed9235b5e35')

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
