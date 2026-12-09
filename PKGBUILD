# Maintainer: GitanElyon gitanelyon@gmail.com

pkgname=monke
pkgver=0.1.0
pkgrel=1
pkgdesc="return to monke with tui typing tests"
url="https://github.com/GitanElyon/monke"
license=("MIT")
makedepends=('cargo')
arch=("x86_64")
provides=("monke")
conflicts=("monke")
source=("$pkgname-$pkgver.tar.gz::https://static.crates.io/crates/$pkgname/$pkgname-$pkgver.crate")
sha256sums=('c8238fded9497131b048e417727ac42e65ca7dfcde01144ef4d35b98cc7dc2e2')


prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --all-features
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo test --frozen --all-features
}

package() {
    install -Dm0755 -t "$pkgdir/usr/bin/" "$srcdir/$pkgname-$pkgver/target/release/$pkgname"
    install -Dm0644 "$srcdir/$pkgname-$pkgver/LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
