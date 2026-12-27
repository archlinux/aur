# Maintainer: beefsizzle <291534302+beefsizzle@users.noreply.github.com>

pkgname=cyclorama
pkgver=0.1.0
pkgrel=1
pkgdesc='Color-cycling wallpapers for Wayland'
arch=('x86_64' 'aarch64')
url='https://github.com/beefsizzle/cyclorama'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
optdepends=('wl-clipboard: copy pictures for a chatbot from the list')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('bd63a4477a2c7f939c69f7d77a209dd21c7b976051393475551cf77f9ada8d0e')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
    cargo test --frozen
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 target/release/cyclorama -t "$pkgdir/usr/bin/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
