pkgname=qobine
pkgver="2026.12.03"
_release_version="2026-12-03"
pkgrel=1
pkgdesc="High resolution audio player backed by Qobuz. Formaly known as qobuz-player"
arch=('x86_64')
url="https://github.com/SofusA/qobine"
license=('GPL-3.0')
replaces=('qobuz-player')
conflicts=('qobine-git')
depends=('alsa-lib' 'gtk4' 'libadwaita' 'webkitgtk-6.0' 'pango' 'gdk-pixbuf2' 'graphene')
makedepends=('protobuf' 'cargo' 'sqlx-cli')
optdepends=('ttf-font-nerd: glyph support')
source=("qobine-${_release_version}.tar.gz::https://github.com/SofusA/qobine/archive/refs/tags/v${_release_version}.tar.gz")
sha256sums=('6f74b4731ff3f374c2a0521c31dc835f0beac74f1bd204f402fec5bc298455fb')
options=('!lto')

prepare() {
    cd "${pkgname}-${_release_version}"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch  --target $(rustc --print host-tuple)
}

build() {
    cd "${pkgname}-${_release_version}"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target

    # Force recompilation of web-module so rust-embed picks up assets
    cargo clean -p web-module

    # Build the database
    export DATABASE_URL="sqlite:///tmp/qobuz-player.db"
    cargo sqlx db create
    cargo sqlx migrate run --source player-module/migrations

    # Build the program
    cargo build --frozen --release
}

package() {
    cd ${pkgname}-${_release_version}

    # Install the binaries for the players
    install -Dm0755 -t "$pkgdir/usr/bin/" target/release/{qobine-gtk,qobine-tui,qobine-web}
    # Install the binaries for the disconnect service
    install -Dm0755 -t "$pkgdir/usr/bin/" target/release/{qobine-connect,disconnect-server}

}
