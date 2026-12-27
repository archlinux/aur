# Maintainer: Ryan Petris <ryan@petris.net>

pkgname=cordial-bluetooth
pkgver=0.11.3
pkgrel=1
pkgdesc='Desktop, terminal, and command-line manager for Cordial Bluetooth adapters'
url='https://github.com/ryanpetris/cordial'
arch=('x86_64')
license=('MIT')
depends=(
    'adwaita-icon-theme'
    'cairo'
    'dconf'
    'glib2'
    'glibc'
    'gtk4'
    'hicolor-icon-theme'
    'libadwaita'
    'libgcc'
    'librsvg'
    'pango'
    'systemd'
)
makedepends=('cargo' 'python')
conflicts=('cordial')
source=("cordial-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
b2sums=('8c0ac320e679bfb131a707e79e27131882a53ee38af6df360cce0ef3c97c8b8da1ab0a3d55acb987be940cd3f4316cf5807fe90bce1d692474e1b7bb4b0685a6')

prepare() {
    cd "cordial-$pkgver/rust"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
    cd "cordial-$pkgver/rust"
    export RUSTUP_TOOLCHAIN=stable
    export CORDIAL_VERSION="$pkgver"
    cargo build --frozen --release -p cordial --target-dir target
}

check() {
    cd "cordial-$pkgver"
    glib-compile-schemas --strict --dry-run packaging
    test "$(rust/target/release/cordial --version)" = "cordial $pkgver"
}

package() {
    cd "cordial-$pkgver"
    install -Dm755 rust/target/release/cordial -t "$pkgdir/usr/bin/"
    install -Dm644 configs/50-cordial.rules -t "$pkgdir/usr/lib/udev/rules.d/"
    install -Dm644 packaging/dev.petris.cordial.gschema.xml -t "$pkgdir/usr/share/glib-2.0/schemas/"
    install -Dm644 packaging/dev.petris.cordial.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 packaging/icons/app-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/dev.petris.cordial.png"
    install -Dm644 packaging/icons/app.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dev.petris.cordial.svg"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"

    local doc="$pkgdir/usr/share/doc/$pkgname"
    install -d "$doc"
    cp -r docs proto "$doc/"
    export RUSTUP_TOOLCHAIN=stable
    CARGO_NET_OFFLINE=true python rust/tools/dependency_notices.py \
        --target x86_64-unknown-linux-gnu --output "$doc"
    printf '%s\n' "$pkgver" > "$doc/VERSION"

    # Arch's rust package installs the standard library notices outside rustup's layout.
    local sysroot
    sysroot=$(rustc --print sysroot)
    if [[ -f "$sysroot/share/licenses/rust/COPYRIGHT-library.html.rustc" ]]; then
        install -Dm644 "$sysroot/share/licenses/rust/COPYRIGHT-library.html.rustc" "$doc/notices/rust/COPYRIGHT-library.html"
        cp -r "$sysroot/share/doc/rustc/licenses" "$doc/notices/rust/"
    fi
}
