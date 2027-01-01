# Maintainer: Gannitto <danilaserezhin@gmail.com>
pkgname=gannitto-world-git
pkgver=r432.507a4da
pkgrel=1
pkgdesc="Pixel-art indie sandbox game (latest version from Git)"
arch=('any')
url="https://github.com"
license=('GPL-3.0-or-later')
depends=(
    'python'
    'python-numpy'
    'python-pillow'
    'python-pygame'
    'python-pyperclip'
    'python-upnpclient'
    'python-vnoise'
)
makedepends=('git')
provides=('gannitto-world')
conflicts=('gannitto-world')
source=("git+https://github.com/Gannitto/Gannitto-World/")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/Gannitto-World"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
    install -d "${pkgdir}/opt/gannitto-world-git"
    install -d "${pkgdir}/usr/bin"
    install -d "${pkgdir}/usr/share/applications"
    install -d "${pkgdir}/usr/share/pixmaps"

    cp -r "${srcdir}/Gannitto-World/"* "${pkgdir}/opt/gannitto-world-git/"

    cat << 'EOF' > "${pkgdir}/usr/bin/gannitto-world"
#!/bin/sh
cd /opt/gannitto-world-git || exit 1
exec python Gannitto_world.py "$@"
EOF
    chmod 755 "${pkgdir}/usr/bin/gannitto-world"

    install -Dm644 "${srcdir}/Gannitto-World/Images/Icon.png" "${pkgdir}/usr/share/pixmaps/gannitto-world.png"
    cat << 'EOF' > "${pkgdir}/usr/share/applications/gannitto-world.desktop"
[Desktop Entry]
Type=Application
Name=Gannitto World
Comment=Pixel-art indie sandbox game
Exec=gannitto-world
Icon=gannitto-world
Terminal=false
Categories=Game;
EOF
}

