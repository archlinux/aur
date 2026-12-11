# Maintainer: lemonxah <lemonxah@gmail.com>
pkgname=zestpen
pkgver=1.1.1
pkgrel=1
pkgdesc="Stream your desktop to an Android tablet and use it as a drawing tablet"
arch=('x86_64')
url="https://github.com/lemonxah/zestpen"
license=('MIT')
depends=(
    'gstreamer'
    'gst-plugins-base'
    'gst-plugins-good'
    'gst-plugins-ugly'
    'gst-plugins-bad'      # For VA-API encoder
    'gst-plugin-va'        # VA-API GStreamer plugin
    'pipewire'
    'libpipewire'
    'xdg-desktop-portal'
    'avahi'                # For mDNS service discovery
    'hicolor-icon-theme'
)
makedepends=(
    'rust'
    'cargo'
    'clang'
    'pkgconf'
)
optdepends=(
    'gst-plugins-bad: NVIDIA NVENC encoder support'
    'intel-media-driver: Intel VA-API support'
    'libva-mesa-driver: AMD VA-API support'
)
provides=('drawing-tablet')
conflicts=('drawing-tablet')
replaces=('drawing-tablet')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('033d5a72c1a41c24657c3d9d9700059b55d3a747f8f11e253846a3645155c4f1')

prepare() {
    cd "zestpen-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "zestpen-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --release --locked --bin zestpen-server
}

check() {
    cd "zestpen-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --release --locked --bin zestpen-server
}

package() {
    cd "zestpen-$pkgver"
    
    # Install binary
    install -Dm755 "target/release/zestpen-server" "$pkgdir/usr/bin/zestpen-server"
    ln -s zestpen-server "$pkgdir/usr/bin/drawing-tablet"
    
    # Install desktop file
    install -Dm644 "pkg/zestpen.desktop" "$pkgdir/usr/share/applications/zestpen.desktop"
    
    # Install icon
    install -Dm644 "crates/zestpen-server/assets/icon.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/zestpen.png"
    
    install -Dm644 "pkg/60-zestpen.rules" "$pkgdir/usr/lib/udev/rules.d/60-zestpen.rules"

    # Install license
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    
    # Install documentation
    install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}
