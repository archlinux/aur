# Maintainer: Alexey Manukhin <axxapy at gmail dot com>
# SPDX-License-Identifier: 0BSD

pkgname=freeze-shot
pkgver=0.3.0
pkgrel=1
pkgdesc='Select regions and windows from a frozen Hyprland desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/axxapy/freeze-shot'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++' 'hyprland' 'hyprlang>=0.5.0' 'libhyprlang.so')
makedepends=('cargo' 'gcc' 'pkgconf')
# Rust's LLD cannot consume GCC LTO bytecode from the C++ Hyprlang bridge.
options=('!lto')
optdepends=('wl-clipboard: copy screenshots to the clipboard'
            'libnotify: desktop notifications'
            'satty: annotate saved screenshots')
_commit=5c2461124e8ec86c54c24879ca409e53c2ce5be0
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('5529888324ff2a6d2d2ff71da9de7dd44551da8a430f5ca54769da6b55f7fc9d')

prepare() {
    cd "$pkgname-$_commit"
    cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
}

build() {
    cd "$pkgname-$_commit"
    cargo build --frozen --release --target-dir target
}

check() {
    cd "$pkgname-$_commit"
    XDG_CONFIG_HOME="$srcdir/empty-config" cargo test --frozen --release --target-dir target
}

package() {
    cd "$pkgname-$_commit"
    install -Dm755 target/release/freeze-shot "$pkgdir/usr/bin/freeze-shot"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 freeze-shot.conf "$pkgdir/usr/share/doc/$pkgname/freeze-shot.conf"
}
