pkgname=pica-desktop-bin
pkgver=0.2.31
pkgrel=1
pkgdesc='Native Magpie and local agent configuration desktop client'
arch=('x86_64')
url='https://github.com/ca-x/pica'
license=('GPL-3.0-only' 'MIT')
depends=('gtk4' 'gcc-libs' 'glibc' 'libx11' 'libxkbcommon' 'wayland')
optdepends=('pica: terminal interface')
provides=('pica-desktop')
conflicts=('pica-desktop')
source=("pica-desktop-$pkgver.tar.gz::$url/releases/download/desktop-v$pkgver/pica-desktop-linux-x86_64.tar.gz")
sha256sums=('bb6b8cf44b0d731aafaeb88d6456a8f87dc6e201592da37c9e11917da5a117d8')

package() {
    install -Dm755 pica-desktop "$pkgdir/usr/bin/pica-desktop"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/icons-LICENSE"
    install -Dm644 pica.png "$pkgdir/usr/share/pixmaps/pica.png"
    install -d "$pkgdir/usr/share/applications"
    cat > "$pkgdir/usr/share/applications/org.czyt.pica.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Pica
Exec=pica-desktop
Icon=pica
Terminal=false
Categories=Development;Utility;
EOF
}
