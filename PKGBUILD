# Maintainer: Sven-Hendrik Haase <svenstaro@archlinux.org>

pkgname=topcoat-cli
pkgver=0.12.1
pkgrel=1
pkgdesc='A batteries-included framework for building web apps'
arch=('x86_64')
url='https://github.com/tokio-rs/topcoat'
license=('MIT')
depends=('libgcc' 'glibc')
makedepends=('rust')
source=("$pkgname-$pkgver.tar.gz::https://github.com/tokio-rs/topcoat/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('92009e8f37da9709f5611073a7feb04817ee3e5739f9ffcd95d514e5372f5e14ea7c8de18f3fb01bed5c68befb267b05803bee1e90fe4b13787d6cc2686d8877')

build() {
    cd "topcoat-$pkgver"

    export CFLAGS+=' -ffat-lto-objects'
    cargo build --locked --release -p topcoat-cli
}

package() {
    cd "topcoat-$pkgver"
    install -Dm755 -t "$pkgdir/usr/bin" \
        "target/release/topcoat" \
        "target/release/cargo-topcoat"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
