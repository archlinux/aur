# Maintainer: Azytar

pkgname=maverick-git
pkgver=2.0.0.r0.ga348b51
pkgrel=1
pkgdesc='Scrolling tiling window manager for X11 with live window previews and TOML configuration (development version)'
arch=('x86_64')
url='https://github.com/Azytar/Maverick'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libx11' 'libxcb')
makedepends=('cargo' 'git')
optdepends=('alacritty: default terminal shortcut'
            'rofi: default application launcher shortcuts')
provides=("maverick=${pkgver}")
conflicts=('maverick')
source=("maverick-git::git+${url}.git#branch=develop")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$pkgname"
    git describe --tags --long --abbrev=7 --match 'v[0-9]*' |
        sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/; s/-/./g'
}

prepare() {
    cd "$srcdir/$pkgname"
    cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
    cd "$srcdir/$pkgname"
    export CARGO_TARGET_DIR="$PWD/target"
    export CARGO_PROFILE_RELEASE_STRIP=none
    MAVERICK_BUILD_REVISION=$(git rev-parse HEAD)
    export MAVERICK_BUILD_REVISION
    cargo build --frozen --release -p maverick
}

check() {
    cd "$srcdir/$pkgname"
    export CARGO_TARGET_DIR="$PWD/target"
    cargo test --frozen --workspace
    target/release/maverick --check-config config/config.toml
}

package() {
    cd "$srcdir/$pkgname"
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
