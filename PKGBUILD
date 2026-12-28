# Maintainer: Azytar

pkgname=maverick
pkgver=2.0.0
pkgrel=1
pkgdesc='Scrolling tiling window manager for X11 with live window previews and TOML configuration'
arch=('x86_64')
url='https://github.com/Azytar/Maverick'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libx11' 'libxcb')
makedepends=('cargo')
optdepends=('alacritty: default terminal shortcut'
            'rofi: default application launcher shortcuts')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6ee4668a8617c854fa09767b6801e86593bf4c29074772ebc2d89562836ed699')

prepare() {
    cd "$srcdir/Maverick-$pkgver"
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$srcdir/Maverick-$pkgver"
    export CARGO_TARGET_DIR="$PWD/target"
    export CARGO_PROFILE_RELEASE_STRIP=none
    cargo build --frozen --release -p maverick
}

check() {
    cd "$srcdir/Maverick-$pkgver"
    export CARGO_TARGET_DIR="$PWD/target"
    cargo test --frozen --workspace
    target/release/maverick --check-config config/config.toml
}

package() {
    cd "$srcdir/Maverick-$pkgver"
    install -Dm755 target/release/maverick "$pkgdir/usr/bin/maverick"
    install -Dm644 -t "$pkgdir/usr/share/doc/maverick" README.md README.es.md CHANGELOG.md
    install -Dm644 -t "$pkgdir/usr/share/doc/maverick/examples" config/*.toml

    install -d "$pkgdir/usr/share/xsessions"
    cat > "$pkgdir/usr/share/xsessions/maverick.desktop" <<'EOF'
[Desktop Entry]
Name=Maverick
Comment=Scrolling tiling window manager for X11
Comment[es]=Gestor de ventanas en mosaico con desplazamiento horizontal para X11
Exec=/usr/bin/maverick
TryExec=/usr/bin/maverick
Type=Application
EOF
}
