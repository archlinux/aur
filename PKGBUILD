# Maintainer: Shreyan Parajuli <shreyanparajuli@sysnefo.com>
pkgname=vsrustium-bin
pkgver=1.150.0.1
pkgrel=1
pkgdesc="Native Rust-based VS Code alternative"
arch=('x86_64')
url="https://github.com/rokartur/rscode"
license=('MIT')
depends=('glibc' 'gcc-libs' 'gtk3' 'webkit2gtk-4.1' 'openssl' 'libx11' 'libxcb' 'libxkbcommon' 'sqlite')
provides=('rscode')
conflicts=('rscode')
options=('!strip')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/RSCode-$pkgver-linux-x64.tar.gz")
sha256sums=('22b06ee8439a5302f0fd0e7e865535c5b340b463c90899e2a5ec73a74c372efc')

package() {
    install -dm755 "$pkgdir/opt/rscode"
    cp -a "$srcdir/RSCode-linux-x64/." "$pkgdir/opt/rscode/"

    install -dm755 "$pkgdir/usr/share/"{applications,pixmaps}
    mv "$pkgdir/opt/rscode/com.rokartur.rscode.desktop" "$pkgdir/usr/share/applications/"
    mv "$pkgdir/opt/rscode/rscode.png" "$pkgdir/usr/share/pixmaps/"
    sed -i -e 's|^Exec=.*|Exec=rscode %U|' -e 's|^Icon=.*|Icon=rscode|' \
        "$pkgdir/usr/share/applications/com.rokartur.rscode.desktop"

    # Launcher
    install -Dm755 /dev/stdin "$pkgdir/usr/bin/rscode" <<'EOF'
#!/bin/sh
exec /opt/rscode/rscode "$@"
EOF
}
