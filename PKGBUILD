# Maintainer: Shreyan Parajuli <shreyanparajuli@sysnefo.com>
pkgname=vsrustium-bin
pkgver=1.148.0.2
pkgrel=1
pkgdesc="Native Rust-based VS Code alternative"
arch=('x86_64')
url="https://github.com/rokartur/vsrustium"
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

provides=('vsrustium')
conflicts=('vsrustium' 'vsrustium-git')

options=('!strip')

source=(
    "vsrustium.tar.gz::https://github.com/rokartur/vsrustium/releases/download/v${pkgver}-insider/VSRustium-${pkgver}-insider-linux-x64.tar.gz"
)

sha256sums=(
    '35417836dee7c85a0526a4700ae20f8fbdccb8420fa4fc8bc92eb74621bce28a'
)

package() {
    local appdir
    appdir=$(dirname "$(find "$srcdir" -type f -name vsrustium -print -quit)")

    [[ -x "$appdir/vsrustium" ]] || {
        error "VSRustium executable not found"
        return 1
    }

    # Install application
    install -dm755 "$pkgdir/opt/vsrustium"
    cp -a "$appdir/." "$pkgdir/opt/vsrustium/"

    # Launcher
    install -dm755 "$pkgdir/usr/bin"

    cat > "$pkgdir/usr/bin/vsrustium" <<'EOF'
#!/bin/sh
cd /opt/vsrustium
exec ./vsrustium "$@"
EOF
    chmod 755 "$pkgdir/usr/bin/vsrustium"

    # Desktop entry
    install -Dm644 \
        "$appdir/com.rokartur.vsrustium.desktop" \
        "$pkgdir/usr/share/applications/com.rokartur.vsrustium.desktop"

    sed -i \
        -e 's|^Exec=.*|Exec=vsrustium %U|' \
        -e 's|^Icon=.*|Icon=vsrustium|' \
        "$pkgdir/usr/share/applications/com.rokartur.vsrustium.desktop"

    # Application icon
    install -Dm644 "$appdir/vsrustium.png" \
        "$pkgdir/usr/share/pixmaps/vsrustium.png"
}
