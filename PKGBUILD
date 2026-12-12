# Maintainer: Alexey Manukhin <axxapy at gmail dot com>
# SPDX-License-Identifier: 0BSD

pkgname=hypr-share-picker
pkgver=0.1.0
pkgrel=1
pkgdesc='Live window, display and region picker for xdg-desktop-portal-hyprland'
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'hyprland' 'hyprlang>=0.5.0' 'libhyprlang.so')
makedepends=('cargo' 'gcc' 'pkgconf')
optdepends=('xdg-desktop-portal-hyprland: portal integration')
# Rust LLD cannot consume GCC LTO bytecode from the Hyprlang bridge.
options=('!lto')
url='https://github.com/axxapy/hypr-share-picker'
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz")
sha256sums=('080d1c41a5fc5f7e9bdf95d7e57f6ddb8031309ab18b4ccf820286f9afed7ea8')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
    cd "$pkgname-$pkgver"
    unset PICKER_STATIC_DEPS
    cargo build --frozen --release --target-dir target
    # Never accidentally package the standalone build, even with --nocheck.
    LC_ALL=C readelf -d "target/release/$pkgname" | grep -F 'Shared library: [libhyprlang.so.'
}

check() {
    cd "$pkgname-$pkgver"
    unset PICKER_STATIC_DEPS
    XDG_CONFIG_HOME="$srcdir/empty-config" cargo test --frozen --release --target-dir target
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/$pkgname" "$pkgdir/usr/bin/$pkgname"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 "$pkgname.conf" "$pkgdir/usr/share/doc/$pkgname/$pkgname.conf"
}
