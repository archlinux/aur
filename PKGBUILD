# Maintainer: Dashie Kattunge
pkgname=neo-lolcat
pkgver=0.2.0
pkgrel=1
pkgdesc="Rust rewrite of lolcat from skyline69 – zero-dependency rainbow text with animations"
url='https://github.com/skyline69/neo-lolcat'
arch=('x86_64')
license=('BSD-3-Clause')
provides=('lolcat')
conflicts=('lolcat')
depends=('glibc' 'libgcc')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('88bc511ebf53bf7a76db37f64eda54fc5492c2d138a405ab13c005fd0ba43c08')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 "target/release/lolcat" -t "$pkgdir/usr/bin"
    if [ -f LICENSE ]; then
        install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
    elif [ -f LICENSE-BSD ]; then
        install -Dm644 LICENSE-BSD -t "$pkgdir/usr/share/licenses/$pkgname"
    fi
}
