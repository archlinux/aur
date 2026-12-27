# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=softscreen
pkgver=0.2.3
pkgrel=1
pkgdesc='Share and receive screens on the local network'
url='https://github.com/ryanpetris/softscreen'
arch=('x86_64')
license=('MIT')
depends=(
    'alsa-lib'
    'glib2'
    'glibc'
    'gst-plugin-pipewire'
    'gst-plugins-bad'
    'gst-plugins-bad-libs'
    'gst-plugins-base'
    'gst-plugins-base-libs'
    'gst-plugins-good'
    'gstreamer'
    'hicolor-icon-theme'
    'libgcc'
    'libnice'
    'libpipewire'
    'libxkbcommon'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
)
makedepends=('cargo' 'clang' 'nodejs>=24' 'npm' 'python')
optdepends=(
    'libx11: X11 display support'
    'libxcb: X11 display support'
    'libxcursor: X11 display support'
    'libxi: X11 display support'
    'libxkbcommon-x11: X11 display support'
    'xdg-desktop-portal: Wayland screen capture with a ScreenCast backend'
    'zenity: X11 pickers without a desktop portal'
)
# Rust's linker needs native code for the PipeWire C wrappers.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
b2sums=('a71f07c077db4710e7969b2c12f707a603173cbb462c718ccc097dd8cf41d60fe51756ee49e0666630149f089553c5c84c22a6174e4e4ee9c3a927a93ee61c80')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target x86_64-unknown-linux-gnu
    npm --prefix web ci --no-audit --no-fund

    # The upstream notice collector expects rustup's layout.
    local sysroot
    sysroot=$(rustc --print sysroot)
    if [[ -f "$sysroot/share/licenses/rust/COPYRIGHT-library.html.rustc" ]]; then
        mkdir -p rust-notices
        ln -sf "$sysroot/share/licenses/rust/COPYRIGHT-library.html.rustc" rust-notices/COPYRIGHT-library.html
        ln -sfn "$sysroot/share/doc/rustc/licenses" rust-notices/licenses
        sed -i 's|rust_docs = sysroot / "share/doc/rust"|rust_docs = Path("rust-notices")|' tools/dependency_notices.py
    fi
}

build() {
    cd "$pkgname-$pkgver"
    export SOFTSCREEN_VERSION="$pkgver"
    cargo build --frozen --release --target-dir target
}

check() {
    cd "$pkgname-$pkgver"
    cargo test --frozen --release --lib --target-dir target
    test "$(target/release/$pkgname --version)" = "$pkgname $pkgver"
    target/release/softscreen --check-media >/dev/null
    npm --prefix web run check
    npm --prefix web test
}

package() {
    cd "$pkgname-$pkgver"
    local app="dev.petris.$pkgname"
    install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin/"
    install -Dm644 "packaging/$app.desktop" -t "$pkgdir/usr/share/applications/"
    install -Dm644 packaging/icons/app-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$app.png"
    install -Dm644 packaging/icons/app.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/$app.svg"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"

    local doc="$pkgdir/usr/share/doc/$pkgname"
    install -d "$doc"
    cp -r README.md docs "$doc/"
    printf '%s\n' "$pkgver" > "$doc/VERSION"
    CARGO_NET_OFFLINE=true python -c 'from pathlib import Path
import sys
from tools.dependency_notices import record
record(Path(sys.argv[1]))' "$doc"
}
