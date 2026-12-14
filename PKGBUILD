# Maintainer: Alexander Björk <aur.operator320@passmail.net>
pkgname=sisr-bin
pkgver=0.6.2
pkgrel=1
pkgdesc="Steam Input System Redirector - Binary"
arch=('x86_64')
url="https://github.com/Alia5/SISR"
license=('GPL-3.0-or-later')
depends=('webkitgtk-6.0' 'gtk4' 'glib2' 'glibc' 'libx11' 'libxext' 'wayland' 'usbip')
optdepends=('viiper: local virtual controller backend')
provides=('sisr')
conflicts=('sisr')
options=('!debug' '!strip')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/SISR-linux_x64-Release.tar.gz"
        "sisr.desktop"
        "sisr.conf"
        "99-sisr.rules")
sha256sums=('393f9662f176fe6b14da23605b0c3a87033e88119c0c3858a6cf0650c5dbe23b'
            '48e579cace9e1bc0442fb80b8892d2dce32c8a1230c79fbb84c70929761ec67d'
            '8bd30d12950f630623b954da8caee6198d89f03d7ba16a25a0e8e96624b7a559'
            'e6484bcff94b3b10464e6bd69f6f75809382b0332db7008a6cfab06d18f5e829')

package() {
    cd "$srcdir"

    install -Dm755 "SISR" "$pkgdir/usr/lib/sisr/SISR"
    install -dm755 "$pkgdir/usr/lib/sisr"
    cp -a --no-preserve=ownership libSDL3.so* "$pkgdir/usr/lib/sisr/"

    install -dm755 "$pkgdir/usr/bin"
    cat << 'EOF' > "$pkgdir/usr/bin/sisr"
#!/bin/sh
export LD_LIBRARY_PATH="/usr/lib/sisr${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
exec /usr/lib/sisr/SISR "$@"
EOF
    chmod 755 "$pkgdir/usr/bin/sisr"

    install -Dm644 "sisr.desktop" "$pkgdir/usr/share/applications/sisr.desktop"
    install -Dm644 "sisr.conf" "$pkgdir/usr/lib/modules-load.d/sisr.conf"
    install -Dm644 "99-sisr.rules" "$pkgdir/usr/lib/udev/rules.d/99-sisr.rules"
}
