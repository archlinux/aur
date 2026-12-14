# Maintainer: Shreyan Parajuli <shreyanparajuli@sysnefo.com>
pkgname=vsrustium-bin
pkgver=1.150.0.1
pkgrel=1
pkgdesc="Native Rust-based VS Code alternative"
arch=('x86_64')
url="https://github.com/rokartur/rscode"
license=('MIT')

depends=(
    'glibc'
    'gcc-libs'
    'gtk3'
    'webkit2gtk-4.1'
    'openssl'
    'libx11'
    'libxcb'
    'libxkbcommon'
    'sqlite'
)

provides=('rscode')

options=('!strip')

source=(
    "rscode.tar.gz::https://github.com/rokartur/rscode/releases/download/v${pkgver}/RSCode-${pkgver}-linux-x64.tar.gz"
)

sha256sums=(
    '22b06ee8439a5302f0fd0e7e865535c5b340b463c90899e2a5ec73a74c372efc'
)

package() {
    local appdir
    appdir=$(dirname "$(find "$srcdir" -type f -name rscode -print -quit)")

    [[ -x "$appdir/rscode" ]] || {
        error "rscode executable not found"
        return 1
    }

    # Install application
    install -dm755 "$pkgdir/opt/rscode"
    cp -a "$appdir/." "$pkgdir/opt/rscode/"

    # Launcher
    install -dm755 "$pkgdir/usr/bin"

    cat > "$pkgdir/usr/bin/rscode" <<'EOF'
#!/bin/sh
cd /opt/rscode
exec ./rscode "$@"
EOF
    chmod 755 "$pkgdir/usr/bin/rscode"

    # Desktop entry
    install -Dm644 \
        "$appdir/com.rokartur.rscode.desktop" \
        "$pkgdir/usr/share/applications/com.rokartur.rscode.desktop"

    sed -i \
        -e 's|^Exec=.*|Exec=rscode %U|' \
        -e 's|^Icon=.*|Icon=rscode|' \
        "$pkgdir/usr/share/applications/com.rokartur.rscode.desktop"

    # Application icon
    install -Dm644 "$appdir/rscode.png" \
        "$pkgdir/usr/share/pixmaps/rscode.png"
}
