# Maintainer: Jorge Cardona
pkgname=ruake
pkgver=0.1.19
pkgrel=1
pkgdesc='Drop-down terminal for GNOME on Wayland'
arch=('x86_64')
url='https://gitlab.com/cardona-oss/ruake'
license=('MIT')
depends=('gtk4' 'gtk4-layer-shell' 'vte4' 'glib2' 'gnome-shell')
makedepends=('cargo' 'make')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
sha256sums=('9e4f75096a5a816149e82ae928a85d45a88d6a5b89a854a7914a4ff1d6eb6b11')

prepare() {
    cd "$pkgname-v$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$pkgname-v$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$pkgname-v$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo test --frozen -p ruake-core
}

package() {
    cd "$pkgname-v$pkgver"
    make install DESTDIR="$pkgdir" PREFIX=/usr
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
