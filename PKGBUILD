# Maintainer: Jorge Cardona
pkgname=ruake
pkgver=0.1.15
pkgrel=1
pkgdesc='Drop-down terminal for GNOME on Wayland'
arch=('x86_64')
url='https://gitlab.com/cardona-oss/ruake'
license=('MIT')
depends=('gtk4' 'vte4' 'glib2' 'gnome-shell')
makedepends=('cargo' 'make')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
sha256sums=('7a7a8166f53728acf44309b940c77c81e20742621f74a02bd33308895561386f')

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
