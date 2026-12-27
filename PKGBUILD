# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=softsink
pkgver=0.3.11
pkgrel=1
pkgdesc='Viewer for UVC capture cards'
url='https://github.com/ryanpetris/softsink'
arch=('x86_64')
license=('MIT')
depends=(
    'alsa-lib'
    'glibc'
    'hicolor-icon-theme'
    'libgcc'
    'libjpeg-turbo'
    'libpipewire'
    'libxkbcommon'
    'vulkan-driver'
    'vulkan-icd-loader'
    'wayland'
)
makedepends=('cargo' 'clang' 'python')
optdepends=(
    'libx11: X11 display support'
    'libxcb: X11 display support'
    'libxcursor: X11 display support'
    'libxi: X11 display support'
    'libxkbcommon-x11: X11 display support'
    'pipewire-audio: audio passthrough'
    'wireplumber: ALSA device discovery'
)
# Rust's linker needs native code for the PipeWire C wrappers.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
b2sums=('a3f01531a260f49b4403b0fe00163856ad551de93df89fb7ce49a93a63af34a5e8a077f87099c181f3ed2d58841b219a20e05b3cac6843ebafa154f73be026ea')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target x86_64-unknown-linux-gnu

    # Arch supplies libjpeg-turbo, so omit it from the list of bundled libraries.
    sed -i '/^    if "turbojpeg-sys" in roots:/,/^        ijg_attribution = /d' tools/dependency_notices.py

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
    export SOFTSINK_VERSION="$pkgver"
    export TURBOJPEG_SOURCE=pkg-config
    cargo build --frozen --release --target-dir target
}

check() {
    cd "$pkgname-$pkgver"
    cargo test --frozen --release --lib --target-dir target
    test "$(target/release/$pkgname --version)" = "$pkgname $pkgver"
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
