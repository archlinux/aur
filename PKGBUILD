# Maintainer: pierspad <pierpaolospadafora@proton.me>
pkgname=photocraft-nightly-bin
pkgver=0.24.6.nightly.20261216.49723038103.1.ge7f21abb2042
pkgrel=1
pkgdesc="PhotoCraft image editor - upstream nightly binary"
arch=('x86_64')
url="https://github.com/storytold/photocraft"
license=('MIT' 'Apache-2.0')
depends=('glibc' 'gcc-libs' 'fontconfig' 'libx11' 'libxcursor' 'libxi' 'libxrandr' 'libxkbcommon' 'wayland' 'alsa-lib')
provides=('photocraft')
conflicts=('photocraft' 'photocraft-bin' 'photocraft-git')
source=("https://github.com/storytold/photocraft/releases/download/v0.24.6-nightly.20261216.49723038103.1.ge7f21abb2042/photocraft-0.24.6-nightly.20261216.49723038103.1.ge7f21abb2042-linux-x86_64-nightly.tar.gz")
sha256sums=('2fc9df6f2c25645b768adc1cf2a3b19cc71042df100f3b9b62b9ba888f331a2d')

package() {
    install -Dm755 photocraft "$pkgdir/usr/bin/photocraft"
    install -Dm644 photocraft-nightly.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/photocraft-nightly.png"
    install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
    install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
    for file in NOTICE ATTRIBUTION.md OFL-*.txt; do
        install -Dm644 "$file" "$pkgdir/usr/share/licenses/$pkgname/$file"
    done
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/photocraft-nightly.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=PhotoCraft Nightly
Exec=photocraft %F
Icon=photocraft-nightly
Terminal=false
Categories=Graphics;RasterGraphics;
DESKTOP
}
